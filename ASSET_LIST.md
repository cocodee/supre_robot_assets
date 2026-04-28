# supre_robot_assets

## 概览

这个目录汇总了 RJ2506 机器人相关的核心资产、已整理好的工厂场景，以及几个配套工业部件，便于直接拷贝到新项目或用于 Isaac Sim / USD 场景复用。

适合的用途：
- 直接加载现成场景进行渲染或演示
- 以 RJ2506 为基础继续做控制、物理或运动规划
- 把传送带、托盘、轮子模型拿出来单独复用
- 作为后续资产整理和打包的基础目录

## 目录结构

- `assets/robots/RJ2506/`
- `assets/nvidia_official/Conveyors/ConveyorBelt_A08.usd`
- `assets/nvidia_official/Pallet/pallet.usd`
- `assets/realistic_wheel/final_car_wheel.usd`
- `scenes/factory_with_rj2506_articulation.usd`
- `scenes/factory_with_rj2506_articulation_only.usd`
- `scenes/factory_with_rj2506_complete.usd`
- `scenes/factory_with_rj2506_fixed.usd`
- `scenes/factory_with_rj2506_fixed_backup.usd`
- `scenes/factory_with_rj2506_force_drive.usd`
- `scenes/factory_with_rj2506_physics_ready.usd`
- `scenes/factory_with_rj2506_wheels_only.usd`

## 文件说明与用途

### 1. 机器人资产

#### `assets/robots/RJ2506/`
RJ2506 机器人的完整资产目录。

包含内容：
- `RJ2506.usd`：已导出的机器人 USD 资产
- `urdf/`：URDF 源文件及其变体
- `meshes/`：机器人各部件 STL 网格
- `config/`：关节命名等配置
- `launch/`：ROS / Gazebo 显示与启动文件
- `robot.yaml`：机器人描述入口配置

主要用途：
- 作为移动双臂机器人主资产直接复用
- 从 URDF 重新导入并生成新的 USD
- 修改局部网格、关节定义、末端执行器或传感器配置
- 用于控制、仿真、规划、可视化等开发任务

#### `assets/robots/RJ2506/RJ2506.usd`
RJ2506 的现成 USD 机器人资产。

主要用途：
- 直接引用到 Isaac Sim / USD 场景中
- 避免每次从 URDF 重新导入
- 作为后续场景拼装的基础机器人模型

#### `assets/robots/RJ2506/urdf/`
RJ2506 的 URDF 源文件目录。

主要用途：
- 调整机器人结构、惯量、关节、碰撞体
- 为新的仿真场景重新生成 USD
- 提供 IK、单臂版、固定版等变体参考

#### `assets/robots/RJ2506/meshes/`
RJ2506 各 link 对应的 STL 网格。

主要用途：
- 修改视觉模型或碰撞模型
- 单独提取底盘、轮子、机械臂或夹爪部件
- 作为外部建模与简化碰撞处理的源几何

### 2. 主场景资产

#### `scenes/factory_with_rj2506_fixed.usd`
推荐优先使用的主场景。

特点：
- 已包含工厂环境和 RJ2506
- 从仓库里的使用痕迹看，属于较稳定的版本
- 适合继续做物理调试、渲染和控制测试

主要用途：
- 作为默认起点场景
- 继续添加任务逻辑、相机、传感器或动作脚本
- 验证机器人姿态、底盘、轮子或关节配置

#### `scenes/factory_with_rj2506_complete.usd`
更完整的工厂版本。

特点：
- 语义上对应“完整工厂 + RJ2506”组合
- 通常更适合做演示和整体布局展示

主要用途：
- 端到端演示场景
- 工厂布局、搬运流程、整体渲染

#### `scenes/factory_with_rj2506_articulation.usd`
带 articulation 配置的场景版本。

主要用途：
- 关节驱动测试
- articulation 相关 API 验证
- 控制接口联调

#### `scenes/factory_with_rj2506_articulation_only.usd`
更偏 articulation 验证的精简版场景。

主要用途：
- 单独测试 articulation 根节点与关节结构
- 排查控制句柄、关节发现、物理绑定等问题

#### `scenes/factory_with_rj2506_physics_ready.usd`
偏向“物理就绪”的场景版本。

主要用途：
- 动力学仿真
- 轮子、底盘、关节物理行为验证
- 与控制脚本联动前的物理基础场景

#### `scenes/factory_with_rj2506_force_drive.usd`
带 force drive 语义的场景版本。

主要用途：
- 轮子驱动或关节 drive 参数测试
- 比较不同 drive 模式下的机器人表现

#### `scenes/factory_with_rj2506_wheels_only.usd`
只保留轮子相关重点内容的场景版本。

主要用途：
- 底盘轮系调试
- 轮子 joint、drive、碰撞和物理排查
- 缩小问题范围，避免上层结构干扰

#### `scenes/factory_with_rj2506_fixed_backup.usd`
`factory_with_rj2506_fixed.usd` 的备份版本。

主要用途：
- 对比修复前后差异
- 回滚参考
- 验证某次场景改动是否引入回归

### 3. 配套工业资产

#### `assets/nvidia_official/Conveyors/ConveyorBelt_A08.usd`
NVIDIA 官方 A08 传送带资产。

主要用途：
- 工厂物流线场景搭建
- 搭配 RJ2506 做抓取、搬运、上下料演示
- 作为标准工业传送带组件复用

#### `assets/nvidia_official/Pallet/pallet.usd`
标准托盘资产。

主要用途：
- 轮子、箱体、工件托载
- 工厂仓储/物流类场景搭建
- 与传送带、机器人形成完整任务链

#### `assets/realistic_wheel/final_car_wheel.usd`
写实轮子展示模型。

主要用途：
- 轮胎/轮毂视觉展示
- 作为工件、展示件或静态摆件放入场景
- 替换简化轮子模型以提升渲染效果

## 推荐使用方式

如果你要快速启动一个可用场景，推荐优先使用这套组合：
- 机器人：`assets/robots/RJ2506/RJ2506.usd`
- 主场景：`scenes/factory_with_rj2506_fixed.usd`
- 传送带：`assets/nvidia_official/Conveyors/ConveyorBelt_A08.usd`
- 托盘：`assets/nvidia_official/Pallet/pallet.usd`
- 轮子展示件：`assets/realistic_wheel/final_car_wheel.usd`

如果你要修改机器人定义本身，优先回到：
- `assets/robots/RJ2506/urdf/`
- `assets/robots/RJ2506/meshes/`

## 备注

这个目录是从原始仓库中抽取出的“精选资产子集”。
它并不保证包含原项目运行所需的全部依赖，但已经覆盖了最核心的机器人、场景和工业部件。

## RJ2506 子文件细分说明

### URDF 文件说明

- `assets/robots/RJ2506/urdf/RJ2506.urdf`
  原始完整版 RJ2506 URDF，适合作为结构基线和原始定义参考。

- `assets/robots/RJ2506/urdf/RJ2506_fixed.urdf`
  修复版 URDF，主要用于更稳定地导入 Isaac Sim / PhysX 场景，优先推荐实际使用。

- `assets/robots/RJ2506/urdf/RJ2506_ik.urdf`
  IK 简化版，偏运动学用途，适合逆运动学和规划测试。

- `assets/robots/RJ2506/urdf/RJ2506_leftarm_only.urdf`
  左臂任务版，保留左臂相关主体结构，适合单臂流程验证。

- `assets/robots/RJ2506/urdf/RJ2506_leftarm_only_ik.urdf`
  左臂 IK 简化版，适合单臂逆解与轻量规划。

- `assets/robots/RJ2506/urdf/RJ2506_leftarm_only_noagv.urdf`
  去掉移动底盘的左臂版本，适合把左臂当作固定机械臂使用。

- `assets/robots/RJ2506/urdf/RJ2506_leftarm_only_noagv_floor.urdf`
  在 `noagv` 基础上增加地面固定基座，更适合直接落地仿真。

- `assets/robots/RJ2506/urdf/RJ2506_leftarm_only_nobody.urdf`
  更进一步裁剪机身后的左臂版本，适合纯运动学和算法调试。

- `assets/robots/RJ2506/urdf/RJ2506_leftarm_panda_hand.urdf`
  左臂末端替换成 Panda hand 的版本，适合夹爪抓取和末端执行器实验。

- `assets/robots/RJ2506/urdf/RJ2506.csv`
  机器人相关表格数据，作为补充元数据保留。

### Mesh 文件说明

#### 底盘与主体
- `assets/robots/RJ2506/meshes/base_link.STL`
  机器人底座主 link 网格。

- `assets/robots/RJ2506/meshes/body_link1.STL`
  机器人中段主体结构网格。

- `assets/robots/RJ2506/meshes/body_link2.STL`
  上部主体结构网格，通常与相机、机械臂安装区域相关。

- `assets/robots/RJ2506/meshes/cam_head.STL`
  头部相机组件网格。

#### 驱动轮与脚轮
- `assets/robots/RJ2506/meshes/left_wheel.STL`
  左侧主驱动轮网格。

- `assets/robots/RJ2506/meshes/right_wheel.STL`
  右侧主驱动轮网格。

- `assets/robots/RJ2506/meshes/front_castor_wheel.STL`
  前脚轮轮体网格。

- `assets/robots/RJ2506/meshes/front_castor_roller.STL`
  前脚轮滚子网格。

- `assets/robots/RJ2506/meshes/left_castor_wheel.STL`
  左脚轮轮体网格。

- `assets/robots/RJ2506/meshes/left_castor_roller.STL`
  左脚轮滚子网格。

- `assets/robots/RJ2506/meshes/right_castor_wheel.STL`
  右脚轮轮体网格。

- `assets/robots/RJ2506/meshes/right_castor_roller.STL`
  右脚轮滚子网格。

#### 左臂与左手
- `assets/robots/RJ2506/meshes/left_arm_link0.STL` 到 `left_arm_link4.STL`
  左机械臂各级 link 网格。

- `assets/robots/RJ2506/meshes/left_hand_base.STL`
  左手基座网格。

- `assets/robots/RJ2506/meshes/left_hand_finger1.STL`
  左手手指1网格。

- `assets/robots/RJ2506/meshes/left_hand_finger1_noslider.STL`
  左手手指1去滑块版本网格。

- `assets/robots/RJ2506/meshes/left_hand_finger2.STL`
  左手手指2网格。

- `assets/robots/RJ2506/meshes/left_hand_finger2_noslider.STL`
  左手手指2去滑块版本网格。

- `assets/robots/RJ2506/meshes/left_hand_front_cam.STL`
  左手前置相机网格。

#### 右臂与右手
- `assets/robots/RJ2506/meshes/right_arm_link0.STL` 到 `right_arm_link4.STL`
  右机械臂各级 link 网格。

- `assets/robots/RJ2506/meshes/right_hand_base.STL`
  右手基座网格。

- `assets/robots/RJ2506/meshes/right_hand_finger1.STL`
  右手手指1网格。

- `assets/robots/RJ2506/meshes/right_hand_finger1_noslider.STL`
  右手手指1去滑块版本网格。

- `assets/robots/RJ2506/meshes/right_hand_finger2.STL`
  右手手指2网格。

- `assets/robots/RJ2506/meshes/right_hand_finger2_noslider.STL`
  右手手指2去滑块版本网格。

- `assets/robots/RJ2506/meshes/right_hand_front_cam.STL`
  右手前置相机网格。

## 相对路径修复版 URDF

以下文件是基于原始 URDF 生成的相对路径版本，不修改源文件，仅将 `package://RJ2506/...` 引用改为相对于 `urdf/` 目录的路径。

- `assets/robots/RJ2506/urdf/relpath_RJ2506.urdf`
  完整版 RJ2506 的相对路径版本，适合通用 URDF 加载器直接使用。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_fixed.urdf`
  修复版 RJ2506 的相对路径版本，优先推荐用于 Isaac Sim / PhysX 导入。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_ik.urdf`
  IK 简化版的相对路径版本。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_leftarm_only.urdf`
  左臂任务版的相对路径版本。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_leftarm_only_ik.urdf`
  左臂 IK 简化版的相对路径版本。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_leftarm_only_noagv.urdf`
  无移动底盘左臂版的相对路径版本。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_leftarm_only_noagv_floor.urdf`
  落地固定左臂版的相对路径版本。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_leftarm_only_nobody.urdf`
  进一步裁剪机身左臂版的相对路径版本。

- `assets/robots/RJ2506/urdf/relpath_RJ2506_leftarm_panda_hand.urdf`
  Panda hand 末端版本的相对路径版本。
