# WebGPU + ONNX Runtime 演示

此演示展示如何使用 WebGPU 进行硬件加速，直接在浏览器中运行 AI 模型。

## 演示内容

- **基于浏览器的 AI**: 完全在浏览器中运行模型
- **WebGPU 加速**: 在可用时进行硬件加速推理
- <strong>隐私优先</strong>: 数据不会离开你的设备
- <strong>无需安装</strong>: 可在任何兼容的浏览器中运行
- <strong>平滑回退</strong>: 如果 WebGPU 不可用，则回退到 CPU

## 要求

**浏览器兼容性:**
- Chrome/启用了 WebGPU 的 Edge 113+
- 检查 WebGPU 状态： `chrome://gpu`
- 启用 WebGPU： `chrome://flags/#enable-unsafe-webgpu`

## 运行演示

### 选项 1：本地服务器 (推荐)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### 选项 2：VS Code Live Server

1. 在 VS Code 中安装“Live Server”扩展
2. 右键单击 `index.html` →“使用 Live Server 打开”
3. 演示会自动在浏览器中打开

## 你将看到的内容

1. **WebGPU 检测**: 检查浏览器兼容性
2. <strong>模型加载</strong>: 下载并初始化 MNIST 分类器
3. <strong>推理执行</strong>: 对示例数据进行预测
4. <strong>性能指标</strong>: 显示加载时间和推理速度
5. <strong>结果显示</strong>: 预测置信度和原始输出

## 预期性能

| 执行提供程序 | 模型加载 | 推理 | 说明 |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 秒 | ~10-50 毫秒 | 硬件加速 |
| **CPU (WASM)** | ~2-5 秒 | ~50-200 毫秒 | 软件回退 |

## 故障排除

**WebGPU 不可用:**
- 更新到 Chrome/Edge 113+
- 在以下位置启用 WebGPU： `chrome://flags`
- 检查 GPU 驱动程序是否为最新版本
- 演示会自动回退到 CPU

**加载错误:**
- 确保通过 HTTP 提供服务 (而不是 file://)
- 检查模型下载的网络连接
- 确认 CORS 没有阻止 ONNX 模型加载

**性能问题:**
- 与 CPU 相比，WebGPU 可显著提升速度
- 首次运行可能会因下载模型而较慢
- 后续运行会使用浏览器缓存

## 与 Foundry Local 集成

此 WebGPU 演示通过以下内容补充展示 Foundry Local：

- <strong>客户端推理</strong> 实现极致隐私
- <strong>离线功能</strong> 在无法连接互联网时使用  
- <strong>边缘部署</strong> 适用于资源受限的环境
- <strong>混合架构</strong> 结合本地推理和服务器推理

对于生产应用，可考虑：
- 使用 Foundry Local 进行服务器端推理
- 使用 WebGPU 进行客户端预处理/后处理
- 在本地推理与/远程推理之间实现智能路由

## 技术详情

**所用模型:**
- MNIST 数字分类器 (ONNX 格式)
- 输入：28x28 灰度图像
- 输出：10 类概率分布
- 大小： ~500KB (可快速下载)

**ONNX Runtime Web:**
- 用于 GPU 加速的 WebGPU 执行提供程序
- 用于 CPU 回退的 WASM 执行提供程序
- 自动优化和计算图优化

**浏览器 API:**
- 使用 WebGPU 访问硬件
- 使用 Web Workers 进行后台处理 (未来增强功能)
- 使用 WebAssembly 进行高效计算

## 后续步骤

- 尝试使用自定义 ONNX 模型
- 实现真实的图像上传和分类
- 为更大的模型添加流式推理
- 集成摄像头/麦克风输入

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->