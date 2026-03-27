# 修复server.py路径问题

## 问题描述
server.py中的路径设置可能导致导入错误，需要修复路径设置。

## 当前代码问题
```python
algo_path = os.path.join(os.path.dirname(__file__), '..', '..', '算法')
```

## 修复方案

### 方案1：修复路径设置
将server.py中的路径设置修改为：

```python
# 获取当前文件的目录
current_dir = os.path.dirname(os.path.abspath(__file__))
# 从 安卓前端/api 目录到根目录的路径
root_dir = os.path.join(current_dir, '..', '..')
# 算法目录路径
algo_path = os.path.join(root_dir, '算法')
# 将算法目录添加到Python路径
sys.path.insert(0, os.path.abspath(algo_path))
```

### 方案2：使用相对路径
如果方案1仍有问题，可以使用相对路径：

```python
# 直接使用相对路径
algo_path = os.path.join(os.path.dirname(__file__), '..', '..', '算法')
algo_path = os.path.abspath(algo_path)
sys.path.insert(0, algo_path)
```

### 方案3：调试路径
添加调试代码来检查路径是否正确：

```python
import os
import sys

print("当前文件路径:", os.path.abspath(__file__))
print("当前文件目录:", os.path.dirname(os.path.abspath(__file__)))
print("算法目录路径:", algo_path)
print("算法目录是否存在:", os.path.exists(algo_path))
print("Python路径:", sys.path)
```

## 测试方法

1. 修改server.py中的路径设置
2. 运行server.py：
   ```bash
   cd 安卓前端/api
   python server.py
   ```
3. 检查是否出现导入错误
4. 访问 http://localhost:5000 查看API是否正常运行

## 注意事项

1. 确保算法目录中存在以下文件：
   - 八字排盘算法.py
   - 流年算法.py
   - 大运小运算法.py
   - 纳音五行十二长生旺衰算法.py

2. 如果仍有导入错误，检查：
   - Python版本是否兼容
   - 算法模块的导入语句是否正确
   - 是否缺少依赖包（如lunar-python）

3. 建议在开发环境中设置PYTHONPATH环境变量：
   ```bash
   export PYTHONPATH=$PYTHONPATH:/path/to/禄命/算法
   ```

## 依赖包检查

确保安装了必要的Python包：
```bash
pip install flask flask-cors lunar-python
```