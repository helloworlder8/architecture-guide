# 类设计模式（Transformers 风格）

## Configuration 类

- 继承自基类（如 `PreTrainedConfig`），存放构建模型/服务所需的超参数。
- 提供 `from_pretrained()`、`save_pretrained()` 等统一接口。
- Docstring 中列出所有参数及默认值。

## Model 类（PreTrainedModel）

- 继承 `nn.Module` 及库提供的基类。
- 核心推理/训练逻辑在一个文件中自上而下可见（One Model, One File）。
- 提供 `from_pretrained()`、`save_pretrained()`、`forward()` 等稳定接口。

## Preprocessing 类

- Tokenizer/Processor 等，负责输入到模型可接受格式的转换。
- 与 Configuration、Model 一样，通过 `from_pretrained()` 加载。

## 工厂方法模式（from_pretrained）

- 统一入口：从路径或 Hub 加载配置/模型/预处理，便于复用与缓存。
- 参数可覆盖默认配置，保持最小 API 表面。
