# 成员 A 的 ROS 2 对照笔记

原底盘已有两层闭环。STM32 F405 采集轮速和 IMU、控制电机，RDK X5 汇合 T265、雷达和视觉信息，决定下一步怎么走。换成水下平台后，仍可沿着“测量—估计—目标—控制—执行器”这条链读系统。下面的水下节点和消息流是接口设计示例，尚未部署。

## 先拆开原有的串口协议

| ROS 2 概念 | 对照已有系统 | 水下平台示例 |
| --- | --- | --- |
| Node | 把 X5 的串口解码、融合、运动控制看作三个独立职责。节点可以共用一个进程 | 一个节点读飞控遥测，另一个把 DVL、IMU 和深度送入状态估计 |
| Topic | F405 连续上报数据，融合、记录和诊断可以同时消费 | 发布带采样时间、坐标系的 IMU、速度和深度，保留各自更新率 |
| Service | 上位机发出一次请求并等待简短结果 | 查询当前使用的 DVL 跟踪模式 |
| Action | 执行“去某目标点”，途中需要反馈、取消和最终结果 | 请求下潜到目标深度并保持若干秒，反馈当前深度和剩余时间。底层控制器仍按自己的频率闭环 |

串口是传输介质，Topic、Service、Action 定义的是交互方式，两层可以共存。[ROS 2 官方接口指南](https://github.com/ros2/ros2_documentation/blob/rolling/source/ROS-Framework/Interfaces-Topics-Services-Actions.rst)

## 估计器里的一条速度到底属于谁

轮车上，围栏给长期位置参考，T265 和编码器提供相邻时刻的运动。按 REP-105，可把连续但会漂移的局部估计放在 `odom → base_link`，把相对已知围栏的位置修正放在 `map → odom`。这样定位更新允许地图坐标变化，低层控制仍能使用连续轨迹。tf2 按时间保存并查询坐标关系，外参如 `base_link → dvl_link` 一经标定可静态发布。查观测采样时刻的变换尤其重要，否则转动时会把时延误当安装偏差。[REP-105](https://github.com/ros-infrastructure/rep/blob/master/rep-0105.rst)

`nav_msgs/Odometry` 同时传递估计的位姿、速度及其协方差。常用配对为 `header.frame_id=odom`、`child_frame_id=base_link`。位姿在前者表达，线速度和角速度在后者表达。若 DVL 偏离机体中心，先把测速轴旋到同一机体系，再用刚体关系换算测量点。设 $r$ 从机体中心指向 DVL，二者速度与 $r$、角速度均用机体轴表达，则 $v_{中心}=v_{DVL}-\omega\times r$。它和轮车上偏心安装 T265、IMU 时的转动效应相同。[Odometry 消息定义](https://github.com/ros2/common_interfaces/blob/rolling/nav_msgs/msg/Odometry.msg)

ROS 通常用前、左、上作为机体正轴，局部地理系可用东、北、上（ENU）。部分水下设备采用机体前、右、下（FRD）及世界北、东、下（NED）。这涉及两个坐标系的转换。若已确认某世界向量使用 NED，则其 ENU 分量是 $(E,N,-D)$。机体向量由 FRD 转到前、左、上则是 $(x,-y,-z)$。姿态要同时处理世界基与机体基，简单取反一个俯仰角通常不够。还应同步旋转协方差，并记录深度零点和正方向。[REP-103](https://github.com/ros-infrastructure/rep/blob/master/rep-0103.rst)

## 离开底跟踪范围后，哪些量仍可观测

底跟踪 DVL 量的是载体相对固定底面或反射面的速度。若设备支持水跟踪，此时可能取得相对水体的速度，需加上水体对地速度才能还原对地速度。离底距离增加、反射质量差都可能使底锁丢失。驱动应报告失锁和有效性，不能把无效速度填成零。压力可约束深度，IMU 仍提供角速度和比力，两者单独不足以长期确定水平位置。[DVL 跟踪模式](https://docs.waterlinked.com/dvl/faq/)

EKF 把上一步状态和模型传播成预测，再让独立观测与预测的差值修正状态，观测和过程协方差决定修正幅度。底锁丢失后跳过缺失的对地速度更新，让不确定度随实际模型传播。AquaWAM 在 USIM 中研究传感历史与动作条件下的短时运动预测。若把同一段 IMU、历史速度及推进器指令既用于预测，又当成独立 DVL 观测融合，会重复利用信息并低估不确定度。可以先用有底锁的记录遮掉一段 DVL，对比恒速外推、惯导与学习预测在不同失锁时长下的速度误差。学习预测的实机有效性需要另一组独立数据。[ROS 状态估计的数据准备指南](https://github.com/cra-ros-pkg/robot_localization/blob/rolling-devel/doc/preparing_sensor_data.rst)

## 规划什么时候需要动力学

已知池壁或定位标志，利用它们估计位姿，属于 Localization。若还要从同一批相机或声呐观测估计未知地标和机器人轨迹，问题变成 SLAM。Path Planning 则需要给定起点、目标、障碍及运动约束来选路线。Nav2 的规划器、控制器和任务执行框架可用来理解这几层的接口。定深巡航可以考虑二维投影。需要改变深度穿越洞口时，同一平面位置可能在不同深度分别可通行或被遮挡，此时二维代价地图已经丢失关键几何信息。[Nav2 导航架构](https://docs.nav2.org/jazzy/getting_started/navigation_concepts/) · [二维代价地图](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/costmap_2d/)

三全向轮的运动学把目标机体速度分配为轮速。水下机器人还要回答“要在这个速度和姿态下加速或悬停，六个方向需要多大的力或力矩”。附加质量影响加速，阻尼与水流相对速度有关，重心和浮心的位置影响恢复力矩。控制器求出广义力以后，推进器分配器才计算各桨推力。AISMC 的 45° 水池阶跃可以用来检验姿态跟踪，六足论文关心有足地接触时的平衡。两种工况对同一条几何路径能否执行会给出不同答案。
