# 春风 CFMOTO 450MT 部位标注卡片目录 (`card-catalog.md`)

> 本文件由 `scripts/render_all_cards.py` 从 `assets/hotspots.json` (v5.2) 自动生成，严禁手动修改编号与热区键。
> 共 **33 张** `1080×1224` 固定画幅标注卡，覆盖 6 大子系统、45 个已校准热区。

| 编号 | 卡片标题 | 热区键 (`--parts`) | 源底图 | 说明书页码 |
| --- | --- | --- | --- | --- |
| `450MT_01` | 拆装发动机下护板 | `skid_plate_bolts` | `oil_skid.jpg` | P.106 / P.155 |
| `450MT_02` | 左侧油底壳底部磁性放油螺丝 | `drain_bolt` | `oil_drain.jpg` | P.106 |
| `450MT_03` | 曲轴箱左前侧旋装机油滤芯 | `oil_filter` | `oil_filter.jpg` | P.107 |
| `450MT_04` | 右侧离合盖机油观察视窗 | `oil_sight_glass` | `oil_sight_glass.jpg` | P.105 |
| `450MT_05` | 右侧离合盖机油加注口 | `oil_filler` | `oil_filler.jpg` | P.107 |
| `450MT_06` | 前排气管双氧传感器 | `o2_sensors` | `o2_sensors.jpg` | P.110 |
| `450MT_07` | 左后侧空滤储油/排水管 | `airbox_drain_hose` | `airbox_drain.jpg` | P.111 |
| `450MT_08` | 右侧水箱护板内冷却液副水箱 | `coolant_reservoir` | `coolant_tank.jpg` | P.114 |
| `450MT_09` | 驱动链条垂直松紧度测量 | `chain_slack` | `chain_slack.jpg` | P.120 |
| `450MT_10` | 后轮轴螺母与链条调节器 | `rear_axle_nut`, `chain_adjuster` | `chain_axle.jpg` | P.121 / P.155 |
| `450MT_11` | 20节链条拉长磨损极限 | `chain_20link` | `chain_20link.jpg` | P.121 |
| `450MT_12` | 平叉左侧链条护卡磨损观察口 | `chain_slider_window` | `chain_slider_zoom.jpg` | P.122 |
| `450MT_13` | 左前叉顶盖 TEN 复原阻尼 | `fork_left_rebound` | `fork_left_ten.jpg` | P.130 |
| `450MT_14` | 右前叉顶盖 COMP 压缩阻尼 | `fork_right_comp` | `fork_right_comp.jpg` | P.131 |
| `450MT_15` | 两侧前叉 14mm 弹簧预载螺母 | `fork_preload` | `fork_preload.jpg` | P.132 |
| `450MT_16` | KYB 后减震弹簧预载双锁紧环 | `rear_shock_preload` | `rear_preload.jpg` | P.133 |
| `450MT_17` | 后减震底部 S/H 复原阻尼旋钮 | `rear_shock_rebound` | `rear_rebound.jpg` | P.134 |
| `450MT_18` | 三角摇臂座高 A/B 孔切换 | `seat_hole_a`, `seat_hole_b` | `seat_ab_holes.jpg` | P.135 / P.155 |
| `450MT_19` | 左手把离合器拉杆与拉线微调 | `clutch_lever_freeplay`, `clutch_barrel_adjuster` | `clutch_lever.jpg` | P.100 |
| `450MT_20` | 左侧换挡连杆拉杆与踏杆高度调节 | `shift_linkage_rod`, `shift_thread_d` | `shift_rod.jpg` | P.101 |
| `450MT_21` | 左手把菜单键与独立后轮ABS开关 | `lh_menu_keys`, `rear_abs_button` | `lh_abs_switch.jpg` | P.33 |
| `450MT_22` | 右手把熄火启动一体开关与双闪键 | `rh_kill_start`, `rh_hazard_btn` | `rh_switch_throttle.jpg` | P.34 |
| `450MT_23` | 风挡高低调节旋钮与左侧USB快充口 | `windscreen_knob`, `usb_typec_port` | `windscreen_usb.jpg` | P.39 |
| `450MT_24` | 5寸TFT仪表外框故障与报警指示灯 | `tft_left_mil_abs`, `tft_right_temp_oil` | `tft_icons.jpg` | P.41 |
| `450MT_25` | 前大灯背面底部远近光高低调节螺丝 | `headlight_aim_screw` | `headlight_aim.jpg` | P.142 |
| `450MT_26` | 前制动油壶液位与负压皮碗复位 | `front_brake_diaphragm`, `front_brake_level` | `front_brake_cup.jpg` | P.126 / P.124 |
| `450MT_27` | 右侧车架后制动油壶液位与补液 | `rear_brake_reservoir` | `rear_brake_cup.jpg` | P.126 |
| `450MT_28` | 前后轮ABS轮速传感器与泵体布局 | `front_abs_sensor`, `rear_abs_sensor` | `abs_layout.jpg` | P.128 |
| `450MT_29` | 车身左侧板座垫钥匙锁孔 | `seat_lock_keyhole` | `seat_keyhole.jpg` | P.36 |
| `450MT_30` | 座垫下12V电瓶与正负极拆装顺序 | `underseat_battery` | `battery_underseat.jpg` | P.139 |
| `450MT_31` | 座垫下电瓶后方全车保险丝盒 | `underseat_fuse_box` | `fuse_box_tools.jpg` | P.143 |
| `450MT_32` | 座垫四点卡扣防松脱复装顺序 | `seat_front_mid_hooks`, `seat_rear_latch` | `seat_hooks.jpg` | P.141 |
| `450MT_33` | 车架号VIN、发动机号与整车铭牌位置 | `frame_vin_no`, `engine_serial_no` | `vin_engine_no.jpg` | P.11 |

## 单卡详细文案与参数核对

### 450MT_01 拆装发动机下护板
- **输出文件名**：`450MT_01_拆装发动机下护板.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts skid_plate_bolts --out /tmp/450MT_01.jpg`
- `skid_plate_bolts`：**发动机下护板固定螺栓 (底部共4颗)** — 换油前先拆下护板 · 复装 20~25 N·m (建议点中强度蓝胶)

### 450MT_02 左侧油底壳底部磁性放油螺丝
- **输出文件名**：`450MT_02_左侧油底壳底部磁性放油螺丝.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts drain_bolt --out /tmp/450MT_02.jpg`
- `drain_bolt`：**左侧底磁性放油螺丝 [3] (垂直朝下)** — 17mm套筒 · 25 N·m · 必换新M12垫片 (0010-021014)

### 450MT_03 曲轴箱左前侧旋装机油滤芯
- **输出文件名**：`450MT_03_曲轴箱左前侧旋装机油滤芯.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts oil_filter --out /tmp/450MT_03.jpg`
- `oil_filter`：**左前侧旋装机油滤芯 [4]** — 902碗匙 · 17 N·m · 新胶圈抹油 (0700-070200-00001)

### 450MT_04 右侧离合盖机油观察视窗
- **输出文件名**：`450MT_04_右侧离合盖机油观察视窗.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts oil_sight_glass --out /tmp/450MT_04.jpg`
- `oil_sight_glass`：**右侧离合盖机油观察视窗 (B区标准)** — 热车熄火静置 3~5 分钟 · 垂直地面扶正车身看上下刻线间

### 450MT_05 右侧离合盖机油加注口
- **输出文件名**：`450MT_05_右侧离合盖机油加注口.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts oil_filler --out /tmp/450MT_05.jpg`
- `oil_filler`：**右侧离合盖机油加注口螺塞 [5]** — 连同机滤更换定量加注 2.5 L · SAE 10W-40 JASO MA2

### 450MT_06 前排气管双氧传感器
- **输出文件名**：`450MT_06_前排气管双氧传感器.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts o2_sensors --out /tmp/450MT_06.jpg`
- `o2_sensors`：**前排气管头段双氧传感器 [1]** — 左右排气前段各1颗 · 亮电喷灯优先检查插头与线束

### 450MT_07 左后侧空滤储油/排水管
- **输出文件名**：`450MT_07_左后侧空滤储油_排水管.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts airbox_drain_hose --out /tmp/450MT_07.jpg`
- `airbox_drain_hose`：**左后侧空滤透明储油/排水管 [1]** — 位于左侧小飞轮盖上方 · 涉水或重度非铺装后拔塞排空

### 450MT_08 右侧水箱护板内冷却液副水箱
- **输出文件名**：`450MT_08_右侧水箱护板内冷却液副水箱.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts coolant_reservoir --out /tmp/450MT_08.jpg`
- `coolant_reservoir`：**右侧前叉后方护板内副水箱 (B区标准)** — 冷车扶正观察 FULL~LOW 之间 · 绿乙二醇 (主1.3L+副0.24L)

### 450MT_09 驱动链条垂直松紧度测量
- **输出文件名**：`450MT_09_驱动链条垂直松紧度测量.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts chain_slack --out /tmp/450MT_09.jpg`
- `chain_slack`：**链条下段中点垂直摆幅: 30 ~ 40 mm** — 挂空挡侧撑停放 · 转动后轮找最紧点向上推测垂直位移

### 450MT_10 后轮轴螺母与链条调节器
- **输出文件名**：`450MT_10_后轮轴螺母与链条调节器.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts rear_axle_nut,chain_adjuster --out /tmp/450MT_10.jpg`
- `rear_axle_nut`：**右侧后轮轴螺母 [1] (M16×1.5)** — 调链前先拧松 · 调毕锁紧 105 ~ 110 N·m (严禁涂螺纹胶)
- `chain_adjuster`：**调节螺栓[3] + 锁紧螺母[2] + 平叉对齐刻度** — 左右平叉刻度须完全一致 · 调节螺栓顶死调节块后锁紧[2]

### 450MT_11 20节链条拉长磨损极限
- **输出文件名**：`450MT_11_20节链条拉长磨损极限.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts chain_20link --out /tmp/450MT_11.jpg`
- `chain_20link`：**20节链环(21销)中心距极限: 320.7 mm** — 拉直链条测量 · 超限须整套更换 520-116节链条与前后链盘

### 450MT_12 平叉左侧链条护卡磨损观察口
- **输出文件名**：`450MT_12_平叉左侧链条护卡磨损观察口.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts chain_slider_window --out /tmp/450MT_12.jpg`
- `chain_slider_window`：**左平叉前部链条护卡侧面磨损观察口** — 空挡前推让上链自然下搭 · 内链板上凹缘低于窗口下沿即换

### 450MT_13 左前叉顶盖 TEN 复原阻尼
- **输出文件名**：`450MT_13_左前叉顶盖_TEN_复原阻尼.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts fork_left_rebound --out /tmp/450MT_13.jpg`
- `fork_left_rebound`：**左前叉顶盖 TEN 复原(回弹)阻尼螺丝** — 一字起 · 共20±2档/出厂10档 (逆S回弹快 · 顺H回弹慢)

### 450MT_14 右前叉顶盖 COMP 压缩阻尼
- **输出文件名**：`450MT_14_右前叉顶盖_COMP_压缩阻尼.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts fork_right_comp --out /tmp/450MT_14.jpg`
- `fork_right_comp`：**右前叉(卡钳侧)顶盖 COMP 压缩阻尼螺丝** — 一字起 · 共20±2档/出厂10档 (逆S下压软 · 顺H下压硬)

### 450MT_15 两侧前叉 14mm 弹簧预载螺母
- **输出文件名**：`450MT_15_两侧前叉_14mm_弹簧预载螺母.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts fork_preload --out /tmp/450MT_15.jpg`
- `fork_preload`：**左右前叉 14mm 预载螺母 [2] 与刻线环 [1]** — 14mm扳手顺H增硬 · 左右前叉露出的水平刻线环数须一致

### 450MT_16 KYB 后减震弹簧预载双锁紧环
- **输出文件名**：`450MT_16_KYB_后减震弹簧预载双锁紧环.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts rear_shock_preload --out /tmp/450MT_16.jpg`
- `rear_shock_preload`：**后减震顶部弹簧预载双锁紧环 [1~3]** — 用座垫背面月牙扳手 · 三箱版标准座高下调4圈 / 低座下调6圈

### 450MT_17 后减震底部 S/H 复原阻尼旋钮
- **输出文件名**：`450MT_17_后减震底部_S_H_复原阻尼旋钮.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts rear_shock_rebound --out /tmp/450MT_17.jpg`
- `rear_shock_rebound`：**后减震下脚 S/H 复原(回弹)阻尼螺丝 [1]** — 一字起 · 共20±2档/出厂10档 (顺H回弹慢 · 逆S回弹快)

### 450MT_18 三角摇臂座高 A/B 孔切换
- **输出文件名**：`450MT_18_三角摇臂座高_A_B_孔切换.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts seat_hole_a,seat_hole_b --out /tmp/450MT_18.jpg`
- `seat_hole_a`：**A孔 · 820mm 原厂标准座高 (前上孔)** — M10×1.25×50 下安装螺栓 · 涂中强度螺纹胶锁紧 45~50 N·m
- `seat_hole_b`：**B孔 · 800mm 低座 (后下孔降15~20mm)** — 将后减震下端移至B孔 · 同样涂中强度螺纹胶锁紧 45~50 N·m

### 450MT_19 左手把离合器拉杆与拉线微调
- **输出文件名**：`450MT_19_左手把离合器拉杆与拉线微调.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts clutch_lever_freeplay,clutch_barrel_adjuster --out /tmp/450MT_19.jpg`
- `clutch_lever_freeplay`：**左手把离合器拉杆(手柄) · 空程 10~20mm** — 打正车把测末端球头空程 10~20mm · 或手柄支座缝隙 2mm
- `clutch_barrel_adjuster`：**离合拉线锁紧环[1] + 微调螺母[2]** — 先拧松锁紧环[1] · 旋转调节螺母[2]对准行程后再锁紧[1]

### 450MT_20 左侧换挡连杆拉杆与踏杆高度调节
- **输出文件名**：`450MT_20_左侧换挡连杆拉杆与踏杆高度调节.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts shift_linkage_rod,shift_thread_d --out /tmp/450MT_20.jpg`
- `shift_linkage_rod`：**左侧换挡连杆拉杆[3] + 正反牙锁紧螺母[2]** — 松上下螺母[2]转拉杆[3]调踏杆高度(±10mm) · 锁紧 6 N·m
- `shift_thread_d`：**拉杆上下两端露丝 D: 须一致保持 5~11mm** — 上下露出的螺纹长度必须相等 · 左下[1]为脚踏换挡杆头

### 450MT_21 左手把菜单键与独立后轮ABS开关
- **输出文件名**：`450MT_21_左手把菜单键与独立后轮ABS开关.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts lh_menu_keys,rear_abs_button --out /tmp/450MT_21.jpg`
- `lh_menu_keys`：**左手把仪表四向菜单键与 ENT 确认键 [2]** — 短按 ENT 进设置 · 在剩余保养里程处长按 ENT 10秒清零
- `rear_abs_button`：**左手把内侧独立后轮 ABS 物理开关 [5]** — 通电静止长按 >2秒关闭后轮ABS(越野) · 熄火重开自动恢复

### 450MT_22 右手把熄火启动一体开关与双闪键
- **输出文件名**：`450MT_22_右手把熄火启动一体开关与双闪键.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts rh_kill_start,rh_hazard_btn --out /tmp/450MT_22.jpg`
- `rh_kill_start`：**右手把熄火/电启动一体翘板开关 [2]** — 上推紧急断电熄火 · 下按电启动 (油门转把自由行程 2~5mm)
- `rh_hazard_btn`：**右手把底部红色三角双闪警示灯键 [3]** — 通电按下开启前后双闪灯 · 拔钥匙离车前注意关闭防亏电

### 450MT_23 风挡高低调节旋钮与左侧USB快充口
- **输出文件名**：`450MT_23_风挡高低调节旋钮与左侧USB快充口.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts windscreen_knob,usb_typec_port --out /tmp/450MT_23.jpg`
- `windscreen_knob`：**风挡两侧高低手拧调节旋钮 [1] (左右各一)** — 拧松左右双旋钮 · 上下调节风挡(50mm行程)后同步拧紧
- `usb_typec_port`：**仪表左下方防水盖内 USB (A+C) 充电口** — 掀开左侧内护板橡胶盖即见 Type-A 与 Type-C 口 · 洗车扣严

### 450MT_24 5寸TFT仪表外框故障与报警指示灯
- **输出文件名**：`450MT_24_5寸TFT仪表外框故障与报警指示灯.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts tft_left_mil_abs,tft_right_temp_oil --out /tmp/450MT_24.jpg`
- `tft_left_mil_abs`：**左框指示灯: [3]电喷故障灯 MIL · [4]ABS灯** — 着车后[3]常亮进车辆信息查故障内容 · 车速>10km/h后[4]应灭
- `tft_right_temp_oil`：**右框红灯: [6]水温(>115℃) · [7]油压低** — 行驶中[6]或[7]红灯亮起须立即安全靠边熄火排查冷却或油位

### 450MT_25 前大灯背面底部远近光高低调节螺丝
- **输出文件名**：`450MT_25_前大灯背面底部远近光高低调节螺丝.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts headlight_aim_screw --out /tmp/450MT_25.jpg`
- `headlight_aim_screw`：**前大灯背面底部中央高低调光齿轮螺丝 [2]** — 用十字螺丝刀[1]从下联板后下方伸入旋转[2]即可调节光束高低

### 450MT_26 前制动油壶液位与负压皮碗复位
- **输出文件名**：`450MT_26_前制动油壶液位与负压皮碗复位.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts front_brake_diaphragm,front_brake_level --out /tmp/450MT_26.jpg`
- `front_brake_diaphragm`：**前刹车油壶盖螺丝[1] + 负压橡胶皮碗[3]** — 刹车片磨损液面下降易吸瘪皮碗 · 拆盖释放负压将[3]展平装回
- `front_brake_level`：**右手把前制动油壶视窗 (MAX~MIN 间 B区)** — 扶正车身摆平手把观察 · 仅限加注同品牌 DOT 4 制动液

### 450MT_27 右侧车架后制动油壶液位与补液
- **输出文件名**：`450MT_27_右侧车架后制动油壶液位与补液.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts rear_brake_reservoir --out /tmp/450MT_27.jpg`
- `rear_brake_reservoir`：**右侧车架后制动油壶 (UPPER~LOWER 间 B区)** — 位于发动机右后侧车架 · 拆螺丝[1]开盖[2]仅加注 DOT 4 制动液

### 450MT_28 前后轮ABS轮速传感器与泵体布局
- **输出文件名**：`450MT_28_前后轮ABS轮速传感器与泵体布局.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts front_abs_sensor,rear_abs_sensor --out /tmp/450MT_28.jpg`
- `front_abs_sensor`：**前轮 ABS 轮速传感器探头 + 车架中部 ABS 泵** — 涉泥后若 ABS 灯常亮 · 优先清理前轮探头泥沙铁屑与感应齿圈
- `rear_abs_sensor`：**后轮右侧卡钳旁 ABS 轮速传感器探头** — 拆装后轮时注意保护传感器线束与齿圈勿磕碰弯曲

### 450MT_29 车身左侧板座垫钥匙锁孔
- **输出文件名**：`450MT_29_车身左侧板座垫钥匙锁孔.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts seat_lock_keyhole --out /tmp/450MT_29.jpg`
- `seat_lock_keyhole`：**车身左侧护板座垫钥匙锁孔 [1]** — 插入车钥匙顺时针旋转解锁 · 向上抬起座垫尾部即可取下

### 450MT_30 座垫下12V电瓶与正负极拆装顺序
- **输出文件名**：`450MT_30_座垫下12V电瓶与正负极拆装顺序.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts underseat_battery --out /tmp/450MT_30.jpg`
- `underseat_battery`：**座垫下 12V 11.2Ah 电瓶 [3] 极性拆装顺序** — 拆电瓶：先拆黑负极(-)再拆红正极(+) · 装电瓶：先红正(+)后黑负(-)

### 450MT_31 座垫下电瓶后方全车保险丝盒
- **输出文件名**：`450MT_31_座垫下电瓶后方全车保险丝盒.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts underseat_fuse_box --out /tmp/450MT_31.jpg`
- `underseat_fuse_box`：**电瓶正后方全车保险丝盒 [1] (座垫下方)** — 熔断后按盒盖同安培数更换 · 调后减震月牙扳手卡在座垫背面

### 450MT_32 座垫四点卡扣防松脱复装顺序
- **输出文件名**：`450MT_32_座垫四点卡扣防松脱复装顺序.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts seat_front_mid_hooks,seat_rear_latch --out /tmp/450MT_32.jpg`
- `seat_front_mid_hooks`：**前槽[1]->[A] · 中舌[2/3]->[B/C]** — 先将座垫前压并向前推，使前中三处挂钩全部卡入油箱与车架
- `seat_rear_latch`：**座垫尾锁销 [4] -> 车尾锁扣 [D]** — 前中挂稳后用力下压座垫尾部听到咔哒锁止声 · 左右轻摇确认

### 450MT_33 车架号VIN、发动机号与整车铭牌位置
- **输出文件名**：`450MT_33_车架号VIN_发动机号与整车铭牌位置.jpg`
- **渲染命令**：`python3 scripts/annotate_part.py --parts frame_vin_no,engine_serial_no --out /tmp/450MT_33.jpg`
- `frame_vin_no`：**VIN钢印[1](右转向柱) · 铭牌[3](左转向柱)** — 上牌与年检拓印位 · 打方向把即可在转向头管两侧看到
- `engine_serial_no`：**发动机号钢印 [2] (左侧磁电机圆盖正下方)** — 位于左曲轴箱底部平面凸台 (272MQ 双缸发动机序列号)
