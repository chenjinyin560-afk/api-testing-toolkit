# API Testing Toolkit

API测试CLI工具，快速测试REST API端点，支持批量测试和性能分析。

## 功能

- 🧪 单个端点测试
- 📊 批量测试
- ⚡ 性能测试
- 📈 响应时间分析
- 📋 报告导出

## 安装

```bash
git clone https://github.com/yourusername/api-testing-toolkit.git
cd api-testing-toolkit
python3 main.py [命令]
```

## 使用

### 测试单个端点

```bash
python3 main.py test https://api.example.com/users
```

**带参数：**
```bash
python3 main.py test https://api.example.com/users \
  --method POST \
  --data '{"name":"John"}' \
  --header "Content-Type: application/json"
```

**输出：**
```
✅ POST https://api.example.com/users
   状态码: 201
   响应时间: 145ms
   响应大小: 234 bytes
   响应头: 5个
   响应体: {"id":101,"name":"John"}...
```

---

### 批量测试

```bash
python3 main.py batch tests.json
```

**配置文件格式（JSON）：**
```json
[
  {
    "name": "获取用户",
    "url": "https://api.example.com/users",
    "method": "GET",
    "timeout": 10
  },
  {
    "name": "创建用户",
    "url": "https://api.example.com/users",
    "method": "POST",
    "data": {"name":"Test"},
    "headers": {"Content-Type":"application/json"},
    "timeout": 10
  }
]
```

**输出：**
```
测试 1/2:
✅ GET https://api.example.com/users

测试 2/2:
✅ POST https://api.example.com/users

📊 测试摘要
总测试数: 2
成功: 2 (100.0%)
失败: 0 (0.0%)
```

---

### 性能测试

```bash
python3 main.py perf https://api.example.com/ping --iter 50
```

**输出：**
```
⚡ 性能测试
============================================
🌐 URL: https://api.example.com/ping
📊 迭代次数: 50

1/50: 123ms (✅)
2/50: 134ms (✅)
...

📊 性能统计:
总请求: 50
成功: 50
失败: 0
成功率: 100.0%
最小: 98.50ms
最大: 234.20ms
平均: 145.30ms
中位数: 142.00ms
标准差: 23.45ms
```

---

### 导出报告

```bash
python3 main.py export report.json
```

## 使用场景

### 场景1：API开发测试
```bash
# 测试新开发的API
python3 main.py test http://localhost:3000/api/users --method POST \
  --data '{"name":"Test User"}'
```

### 场景2：健康检查
```bash
# 定期检查API健康
python3 main.py perf https://api.example.com/health --iter 10
```

### 场景3：批量验证
```bash
# 验证多个端点
python3 main.py batch api-tests.json
```

### 场景4：性能优化
```bash
# 测试API性能
python3 main.py perf https://api.example.com/users --iter 100
```

---

## 技术栈

- Python 3.8+
- 纯Python标准库（无外部依赖）
- HTTP客户端

---

## 对比

| 特性 | API Testing Toolkit | Postman | curl |
|------|-------------------|----------|-------|
| 批量测试 | ✅ | ✅ | ❌ |
| 性能测试 | ✅ | 部分支持 | ❌ |
| 命令行 | ✅ | ❌ | ✅ |
| 学习曲线 | 简单 | 中等 | 中等 |
| 自动化 | ✅ | ⚠️ | ⚠️ |

**定位：** 轻量级API测试工具，适合开发者快速验证。

---

## 路线图

- [ ] 更多认证方式（OAuth, JWT）
- [ ] 请求拦截
- [ ] 响应断言
- [ ] 并发测试优化
- [ ] Web界面

---

## 许可证

MIT License

---

## 作者

由AI助手创建。

---

**让API测试变得简单。**
