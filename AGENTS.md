# 禄命法排盘系统 - 开发维护指南

## 项目概述
禄命法八字排盘系统，采用 Python Flask 后端 + HTML/CSS/JavaScript 前端的混合架构。

## 目录结构

```
禄命/
├── 安卓前端/                    # Web前端目录
│   ├── api/
│   │   └── server.py           # Flask API服务（排盘、大运小运、流年）
│   ├── common/
│   │   ├── database.js         # IndexedDB数据库模块（含去重功能）
│   │   └── cloud-api.js        # 云端API模块（含微信登录预留WechatAuth类）
│   ├── 首页排盘/                # 排盘主页面
│   │   ├── index.html          # 排盘界面（含时区选择、位置获取UI）
│   │   ├── script.js           # 排盘逻辑（含时间、位置初始化）
│   │   └── style.css           # 样式文件
│   ├── 用户管理/                # 用户管理页面
│   │   ├── index.html          # 创建/登录本地用户界面
│   │   ├── script.js           # 用户管理逻辑
│   │   └── style.css           # 样式文件
│   ├── 调试/                   # 调试工具页面
│   │   └── index.html          # 调试页面（测试数据库、去重等功能）
│   ├── records/                # 记录列表页面
│   └── professional/           # 专业版页面（预留）
├── 算法/                        # Python算法模块
│   ├── 八字排盘算法.py          # 八字计算核心算法
│   ├── 大运小运算法.py          # 大运小运计算
│   ├── 流年算法.py              # 流年流月流日计算
│   ├── 纳音五行十二长生旺衰算法.py  # 纳音和十二长生
│   └── 禄命神煞排列算法.py      # 神煞排列（新增）
├── .opencode/                   # AI辅助开发配置
│   └── plans/                   # 实施计划文档
├── 禄命法排盘安卓端软件开发大纲.md  # 项目开发大纲
└── AGENTS.md                    # 本文档（维护指南）
```

## 启动服务

```bash
# 启动API服务
cd 安卓前端/api
python server.py

# 服务地址
# API: http://localhost:5000/api/calculate
# 排盘页面: http://localhost:5000
# 用户管理: http://localhost:5000/用户管理/index.html
# 调试页面: http://localhost:5000/调试/index.html
```

## 核心功能

### 1. 排盘功能
- 八字排盘（年月日时四柱）
- 纳音五行
- 十二长生
- 胎元、命宫、身宫
- 十神排列

### 2. 大运小运流年
- 大运计算（顺行/逆行）
- 小运计算
- 童限计算
- 流年、流月、流日

### 3. 数据管理
- IndexedDB本地存储
- **去重功能**：相同实际时间+性别+八字只保留一条记录
- 游客/本地用户数据分离

### 4. 用户系统
- 游客模式（无需登录）
- 本地用户（单用户，数据保存在localStorage）
- 云端用户（微信登录，预留接口）

### 5. 自动获取
- 自动获取当前时间并设置默认日期
- 自动获取用户地理位置（经度用于真太阳时计算）
- 时区选择支持

## 关键代码文件说明

| 文件 | 功能 | 关键函数 |
|------|------|----------|
| database.js | 数据库操作 | `addRecord()`去重、`checkDuplicateRecord()`检查重复 |
| cloud-api.js | 云端/微信 | `WechatAuth`类、`syncToCloud()` |
| 首页排盘/script.js | 排盘主逻辑 | `initTimeAndLocation()`、`saveRecord()` |
| 用户管理/script.js | 用户管理 | `createLocalUser()`、`loginLocalUser()` |
| api/server.py | 后端API | `/api/calculate`、`/api/dayun`、`/api/liunian` |

## 已知问题和注意事项

### JavaScript变量作用域
- `database.js`在第383行创建全局`db`实例
- 其他脚本文件**不要**重新声明`const db`，直接使用即可

### 去重逻辑
- 检查字段：`actualTime`、`gender`、`year`、`month`、`day`、`hour`
- gender统一使用中文（"男"/"女"）
- 发现重复时删除旧记录，添加新记录

### 时间初始化顺序
```javascript
// 初始化顺序很重要
initDateSelectors();      // 初始化选择器
initDefaultDate();        // 设置默认值1990年（会被覆盖）
await initTimeAndLocation(); // 设置当前日期（覆盖上面的默认值）
```

## API接口文档

### 排盘计算
```
POST /api/calculate
{
    "name": "姓名",
    "gender": "male"|"female",
    "date_type": "solar"|"lunar",
    "solar_year": 1990,
    "solar_month": 5,
    "solar_day": 15,
    "hour": 12,
    "minute": 30,
    "longitude": 120,
    "use_true_solar": true
}
```

### 大运小运
```
POST /api/dayun
{
    "bazi_result": {...},  // 排盘结果
    "gender": "male"|"female",
    "birth_year": 1990,
    "birth_month": 5,
    "birth_day": 15,
    "birth_hour": 12,
    "birth_minute": 30
}
```

### 流年查询
```
GET /api/liunian
返回当前流年、流月、流日信息
```

## 调试方法

### 使用调试页面
访问 http://localhost:5000/调试/index.html

### 浏览器控制台
```javascript
// 检查数据库
const db = new LumingDatabase();
await db.init();
const records = await db.getAllRecords();
console.log(records);

// 检查localStorage
console.log(localStorage.getItem('local_user'));
console.log(localStorage.getItem('current_user'));

// 测试去重
await db.addRecord({
    name: '测试', gender: '男',
    actualTime: '2000-01-01',
    year: '庚辰', month: '戊子', day: '甲子', hour: '甲子'
});
```

## 开发注意事项

1. **前端页面需通过Web服务器访问**，直接打开file://协议可能导致IndexedDB不可用
2. **去重功能**只检查相同的八字，不同时间的相同八字会被分别保存
3. **微信登录**需要申请微信开放平台账号，当前为预留接口
4. **时区选择**影响真太阳时计算，请确保正确配置

## 更新日志

### 2026-03-27
- ✅ 修复去重功能（统一gender格式）
- ✅ 添加实时时间显示
- ✅ 添加位置自动获取
- ✅ 添加时区选择
- ✅ 创建用户管理页面（创建/登录）
- ✅ 添加调试页面
- ✅ 预留微信登录接口
