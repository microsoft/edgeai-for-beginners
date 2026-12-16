# AGENTS.md

> **Hướng dẫn dành cho nhà phát triển đóng góp cho EdgeAI for Beginners**
> 
> Tài liệu này cung cấp thông tin toàn diện cho nhà phát triển, tác nhân AI và người đóng góp làm việc với kho lưu trữ này. Tài liệu đề cập đến quá trình thiết lập, quy trình phát triển, kiểm thử và các phương pháp hay nhất.
> 
> **Cập nhật lần cuối**: Ngày 12 tháng 12 năm 2026 | **Phiên bản tài liệu**: 3.1

## Mục lục

- [Tổng quan dự án](#project-overview)
- [Cấu trúc kho lưu trữ](#repository-structure)
- [Điều kiện tiên quyết](#prerequisites)
- [Lệnh thiết lập](#setup-commands)
- [Quy trình phát triển](#development-workflow)
- [Hướng dẫn kiểm thử](#testing-instructions)
- [Hướng dẫn về kiểu mã](#code-style-guidelines)
- [Hướng dẫn về yêu cầu kéo](#pull-request-guidelines)
- [Hệ thống dịch thuật](#translation-system)
- [Tích hợp Foundry Local](#foundry-local-integration)
- [Xây dựng và triển khai](#build-and-deployment)
- [Sự cố thường gặp và cách khắc phục](#common-issues-and-troubleshooting)
- [Tài nguyên bổ sung](#additional-resources)
- [Ghi chú riêng cho dự án](#project-specific-notes)
- [Nhận trợ giúp](#getting-help)

## Tổng quan dự án

EdgeAI for Beginners là kho lưu trữ giáo dục toàn diện, hướng dẫn phát triển Edge AI bằng các Mô hình Ngôn ngữ Nhỏ (SLM). Khóa học đề cập đến các kiến thức cơ bản về EdgeAI, triển khai mô hình, kỹ thuật tối ưu hóa và các phương thức triển khai sẵn sàng cho môi trường sản xuất bằng Microsoft Foundry Local và nhiều khung AI khác nhau.

**Công nghệ chính:**
- Python 3.8+ cho các mẫu chung; Python 3.11+ cho các mẫu Foundry Local SDK
- .NET C# (AI/Các mẫu ML)
- JavaScript/Node.js với Electron (cho ứng dụng máy tính để bàn)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Khung AI: LangChain, Semantic Kernel, Chainlit
- Tối ưu hóa mô hình: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Loại kho lưu trữ:** Kho nội dung giáo dục gồm 8 mô-đun và 10 ứng dụng mẫu toàn diện

**Kiến trúc:** Lộ trình học tập gồm nhiều mô-đun với các mẫu thực hành minh họa những phương thức triển khai AI biên

## Cấu trúc kho lưu trữ

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Điều kiện tiên quyết

### Công cụ bắt buộc

- **Python 3.11+** - Dành cho các mẫu Foundry Local SDK 2.5.0; các ví dụ khác có thể có yêu cầu riêng
- **Node.js 16+** - Dành cho ứng dụng mẫu Electron
- **Git** - Dùng để quản lý phiên bản
- **Microsoft Foundry Local** - Dùng để chạy các mô hình AI cục bộ

### Công cụ nên dùng

- **Visual Studio Code** - Có các tiện ích mở rộng Python, Jupyter và Pylance
- **Windows Terminal** - Mang lại trải nghiệm dòng lệnh tốt hơn (người dùng Windows)
- **Docker** - Dành cho phát triển trong vùng chứa (không bắt buộc)

### Yêu cầu hệ thống

- **RAM**: Tối thiểu 8GB, nên dùng từ 16GB trở lên cho các tình huống sử dụng nhiều mô hình
- **Dung lượng lưu trữ**: Còn trống từ 10GB trở lên cho mô hình và phần phụ thuộc
- **Hệ điều hành**: Windows 10/11, macOS 11+ hoặc Linux (Ubuntu 20.04+)
- **Phần cứng**: CPU hỗ trợ AVX2; GPU (CUDA, Qualcomm NPU) không bắt buộc nhưng nên có

### Kiến thức tiên quyết

- Hiểu biết cơ bản về lập trình Python
- Quen thuộc với giao diện dòng lệnh
- Hiểu các khái niệm về AI/và ML (để phát triển mẫu)
- Quy trình làm việc với Git và quy trình yêu cầu kéo

## Lệnh thiết lập

### Thiết lập kho lưu trữ

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Thiết lập mẫu Python (các mẫu Module08 và Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Thiết lập mẫu Node.js (Mẫu 08 - Ứng dụng trò chuyện trên Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Thiết lập Foundry Local

Cần có Foundry Local để chạy các mẫu. Tải xuống và cài đặt từ kho lưu trữ chính thức:

**Cài đặt:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Thủ công**: Tải xuống từ [trang bản phát hành](https://github.com/microsoft/Foundry-Local/releases)

**Bắt đầu nhanh:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Lưu ý**: Foundry Local tự động chọn biến thể mô hình phù hợp nhất với phần cứng của bạn (GPU CUDA, Qualcomm NPU hoặc CPU).

### Trạng thái GA và hướng dẫn về API

- Microsoft đã thông báo Foundry Local được cung cấp rộng rãi (GA), nhưng không nên cho rằng mọi SDK hay công cụ đều có cùng vòng đời. Tính đến ngày 2026-12-13, gói Python mới nhất, `foundry-local-sdk` 2.5.0, được phân loại là Alpha trên PyPI; gói 1.2.4 trước đó cũng được phân loại là Alpha. Hãy dùng gói 2.5.0 được ghim phiên bản cho các mẫu này, nhưng mô tả API Python là Alpha cho đến khi siêu dữ liệu gói chính thức xác định bản phát hành GA.
- Foundry Local CLI đang ở trạng thái Preview trên Microsoft Learn. Bản phát hành CLI mới nhất là `cli-preview-0.14.0`; hãy mô tả hướng dẫn CLI là Preview, không phải GA.
- Các ví dụ đám mây Azure trong khóa học sử dụng API tương thích OpenAI v1 của Microsoft Foundry Models đã được cung cấp rộng rãi. Đặt URL cơ sở thành `<resource-endpoint>/openai/v1/`; không thêm tham số `api-version` . Khóa học hiện không sử dụng `azure-ai-projects`, vì vậy đừng thêm mục này làm phần phụ thuộc không được sử dụng.
- Phiên bản tối thiểu của ứng dụng OpenAI Python trong môi trường khóa học là `3.68.0`. Hãy đảm bảo phiên bản tối thiểu này nhất quán trong các tệp requirements và ô cài đặt của notebook.

Tài liệu tham khảo trạng thái chính thức:

- [Thông báo Foundry Local GA](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK trên PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Tài liệu tham khảo Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Vòng đời API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK trên PyPI](https://pypi.org/project/openai/)

## Quy trình phát triển

### Phát triển nội dung

Kho lưu trữ này chủ yếu chứa **nội dung giáo dục Markdown**. Khi thực hiện thay đổi:

1. Chỉnh sửa các tệp `.md` trong thư mục mô-đun phù hợp
2. Tuân theo các kiểu định dạng hiện có
3. Đảm bảo các ví dụ mã chính xác và đã được kiểm thử
4. Cập nhật nội dung đã dịch tương ứng nếu cần (hoặc để quy trình tự động xử lý)

### Phát triển ứng dụng mẫu

Đối với các mẫu Python của Module08 (mẫu 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Đối với các mẫu Python của Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Đối với mẫu Electron (mẫu 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Kiểm thử ứng dụng mẫu

Các mẫu Python không có kiểm thử tự động, nhưng có thể xác thực bằng cách chạy chúng:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Mẫu Electron có hạ tầng kiểm thử:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Hướng dẫn kiểm thử

### Xác thực nội dung

Kho lưu trữ sử dụng quy trình dịch tự động. Không cần kiểm thử thủ công đối với bản dịch.

**Xác thực thủ công đối với các thay đổi nội dung:**
1. Xem trước để kiểm tra cách hiển thị Markdown của `.md` các tệp
2. Xác minh mọi liên kết đều trỏ đến đích hợp lệ
3. Kiểm thử mọi đoạn mã có trong tài liệu
4. Kiểm tra hình ảnh được tải đúng cách

### Kiểm thử ứng dụng mẫu

**Các mẫu/của Module08/08 (ứng dụng Electron) có quy trình kiểm thử toàn diện:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Cần kiểm thử thủ công các mẫu Python:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Hướng dẫn về kiểu mã

### Nội dung Markdown

- Sử dụng thứ bậc tiêu đề nhất quán (# cho tiêu đề, ## cho các phần chính, ### cho các phần phụ)
- Thêm khối mã kèm chỉ định ngôn ngữ: ```python, ```bash, ```javascript
- Tuân theo định dạng hiện có cho bảng, danh sách và phần nhấn mạnh
- Giữ cho các dòng dễ đọc (đặt mục tiêu ~80-100 ký tự, nhưng không bắt buộc nghiêm ngặt)
- Dùng liên kết tương đối cho các tham chiếu nội bộ

### Kiểu mã Python

- Tuân theo quy ước PEP 8
- Dùng gợi ý kiểu khi thích hợp
- Thêm chuỗi tài liệu cho hàm và lớp
- Dùng tên biến có ý nghĩa
- Giữ cho các hàm có phạm vi tập trung và súc tích

### JavaScript/Kiểu mã Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Các quy ước chính:**
- Cấu hình ESLint có sẵn trong mẫu 08
- Dùng Prettier để định dạng mã
- Dùng cú pháp ES6+ hiện đại
- Tuân theo các mẫu hiện có trong mã nguồn

## Hướng dẫn về yêu cầu kéo

### Quy trình đóng góp

1. **Tạo bản phân nhánh kho lưu trữ** và tạo nhánh mới từ `main`
2. **Thực hiện thay đổi** theo hướng dẫn về kiểu mã
3. **Kiểm thử kỹ lưỡng** theo hướng dẫn kiểm thử ở trên
4. **Tạo commit với thông điệp rõ ràng** theo định dạng conventional commits
5. **Đẩy lên bản phân nhánh của bạn** và tạo yêu cầu kéo
6. **Phản hồi ý kiến** của người bảo trì trong quá trình đánh giá

### Quy ước đặt tên nhánh

- `feature/<module>-<description>` - Dành cho tính năng hoặc nội dung mới
- `fix/<module>-<description>` - Dành cho bản sửa lỗi
- `docs/<description>` - Dành cho cải tiến tài liệu
- `refactor/<description>` - Dành cho tái cấu trúc mã

### Định dạng thông điệp commit

Tuân theo [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Ví dụ:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Định dạng tiêu đề
```
[ModuleXX] Brief description of change
```
hoặc
```
[Module08/samples/XX] Description for sample changes
```

### Quy tắc ứng xử

Tất cả người đóng góp phải tuân theo [Quy tắc ứng xử nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/). Vui lòng xem lại [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) trước khi đóng góp.

### Trước khi gửi

**Đối với các thay đổi nội dung:**
- Xem trước tất cả các tệp Markdown đã sửa đổi
- Xác minh liên kết và hình ảnh hoạt động bình thường
- Kiểm tra lỗi chính tả và ngữ pháp

**Đối với các thay đổi mã mẫu (các mẫu/của Module08/08):**
```bash
npm run lint
npm test
```

**Đối với các thay đổi mẫu Python:**
- Kiểm tra để đảm bảo mẫu chạy thành công
- Xác minh xử lý lỗi hoạt động đúng
- Kiểm tra khả năng tương thích với Foundry Local

### Quy trình đánh giá

- Các thay đổi về nội dung giáo dục được đánh giá về tính chính xác và rõ ràng
- Mã mẫu được kiểm thử về chức năng
- Các bản cập nhật bản dịch được GitHub Actions tự động xử lý

## Hệ thống dịch thuật

**QUAN TRỌNG:** Kho lưu trữ này sử dụng GitHub Actions để dịch tự động.

- Các bản dịch nằm trong thư mục `/translations/` thư mục (hơn 50 ngôn ngữ)
- Tự động thông qua quy trình `co-op-translator.yml` tự động hóa
- **KHÔNG chỉnh sửa thủ công các tệp bản dịch** - chúng sẽ bị ghi đè
- Chỉ chỉnh sửa các tệp nguồn tiếng Anh trong thư mục gốc và thư mục mô-đun
- Bản dịch được tự động tạo khi đẩy lên nhánh `main` nhánh

## Tích hợp Foundry Local

Hầu hết các mẫu Module08 đều yêu cầu Microsoft Foundry Local đang chạy.

### Cài đặt và thiết lập

**Cài đặt Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Cài đặt Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Khởi chạy Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Sử dụng SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Xác minh Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Biến môi trường cho các mẫu

Hầu hết các mẫu sử dụng những biến môi trường sau:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Lưu ý**: Foundry Local SDK 2.5.0 chạy suy luận trong cùng tiến trình theo mặc định. Các mẫu sử dụng HTTP tương thích OpenAI phải khởi động tường minh dịch vụ web tùy chọn và dùng URL mà dịch vụ cung cấp. Bí danh trong danh mục và các biến thể hiện có phụ thuộc vào phần cứng và có thể thay đổi theo thời gian. Gói Python được phân loại là Alpha; CLI đang ở trạng thái Preview.

## Xây dựng và triển khai

### Triển khai nội dung

Kho lưu trữ này chủ yếu là tài liệu - không cần quy trình xây dựng nội dung.

### Xây dựng ứng dụng mẫu

**Ứng dụng Electron (các mẫu/của Module08/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Các mẫu Python:**
Không cần quy trình xây dựng - chạy trực tiếp các mẫu bằng trình thông dịch Python.

## Sự cố thường gặp và cách khắc phục

> **Mẹo**: Kiểm tra [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) để xem các sự cố đã biết và cách giải quyết.

### Sự cố nghiêm trọng (Chặn hoạt động)

#### Foundry Local không chạy
**Sự cố:** Các mẫu gặp lỗi kết nối

**Giải pháp:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Sự cố thường gặp (Mức độ vừa phải)

#### Sự cố về môi trường ảo Python
**Sự cố:** Lỗi nhập mô-đun

**Giải pháp:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Sự cố xây dựng Electron
**Sự cố:** Lỗi khi chạy npm install hoặc quá trình xây dựng

**Giải pháp:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Sự cố quy trình làm việc (Mức độ nhẹ)

#### Xung đột trong quy trình dịch
**Sự cố:** Yêu cầu kéo bản dịch xung đột với các thay đổi của bạn

**Giải pháp:**
- Chỉ chỉnh sửa các tệp nguồn tiếng Anh
- Để quy trình dịch tự động xử lý bản dịch
- Nếu xảy ra xung đột, hãy hợp nhất `main` vào nhánh của bạn sau khi các bản dịch được hợp nhất

#### Lỗi tải mô hình
**Sự cố:** Foundry Local không tải được mô hình

**Giải pháp:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Tài nguyên bổ sung

### Lộ trình học tập
- **Lộ trình cho người mới bắt đầu:** Mô-đun 01-02 (7-9 giờ)
- **Lộ trình trung cấp:** Mô-đun 03-04 (9-11 giờ)
- **Lộ trình nâng cao:** Mô-đun 05-07 (12-15 giờ)
- **Lộ trình chuyên sâu:** Mô-đun 08 (8-10 giờ)
- **Workshop thực hành:** Tài liệu Workshop (6-8 giờ)

### Nội dung chính của mô-đun
- **Module01:** Kiến thức cơ bản về EdgeAI và các nghiên cứu tình huống thực tế
- **Module02:** Mô hình ngôn ngữ nhỏ (SLM) các họ mô hình và kiến trúc
- **Module03:** Chiến lược triển khai cục bộ và trên đám mây
- **Module04:** Tối ưu hóa mô hình với nhiều framework (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - vận hành trong môi trường sản xuất
- **Module06:** Tác tử AI và gọi hàm
- **Module07:** Triển khai dành riêng cho từng nền tảng
- **Module08:** Bộ công cụ Foundry Local với 10 ví dụ toàn diện

### Các phụ thuộc bên ngoài
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Môi trường chạy mô hình AI cục bộ với API tương thích OpenAI
  - [Tài liệu](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework tối ưu hóa
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Bộ công cụ tối ưu hóa mô hình
- [OpenVINO](https://docs.openvino.ai/) - Bộ công cụ tối ưu hóa của Intel

## Ghi chú dành riêng cho dự án

### Các ứng dụng mẫu của Module08

Kho lưu trữ bao gồm 10 ứng dụng mẫu toàn diện:

1. **01-Khởi động nhanh với REST Chat** - Tích hợp OpenAI SDK cơ bản
2. **02-Tích hợp OpenAI SDK** - Các tính năng SDK nâng cao
3. **03-Khám phá và đánh giá mô hình** - Công cụ so sánh mô hình
4. **04-Ứng dụng RAG với Chainlit** - Tạo sinh tăng cường truy xuất
5. **05-Điều phối nhiều tác tử** - Phối hợp tác tử cơ bản
6. **06-Bộ định tuyến mô hình dưới dạng công cụ** - Định tuyến mô hình thông minh
7. **07-Khách API trực tiếp** - Tích hợp API cấp thấp
8. **08-Ứng dụng trò chuyện Windows 11** - Ứng dụng máy tính để bàn Electron gốc
9. **09-Hệ thống nhiều tác tử nâng cao** - Điều phối tác tử phức tạp
10. **10-Framework Foundry Tools** - LangChain/Tích hợp Semantic Kernel

### Các ứng dụng mẫu của Workshop

Workshop bao gồm 6 buổi học theo lộ trình tăng dần, với các phần triển khai thực tế:

1. **Buổi 01** - Khởi tạo trò chuyện với tích hợp Foundry Local
2. **Buổi 02** - Quy trình RAG và đánh giá bằng RAGAS
3. **Buổi 03** - Đánh giá các mô hình mã nguồn mở
4. **Buổi 04** - So sánh và lựa chọn mô hình
5. **Buổi 05** - Hệ thống điều phối nhiều tác tử
6. **Buổi 06** - Định tuyến mô hình và quản lý quy trình

Mỗi ví dụ minh họa các khía cạnh khác nhau của việc phát triển AI biên với Foundry Local.

### Các cân nhắc về hiệu năng

- SLM được tối ưu hóa để triển khai ở biên (2-16GB RAM)
- Suy luận cục bộ cho thời gian phản hồi từ 50 đến 500 ms
- Các kỹ thuật lượng tử hóa giúp giảm kích thước 75% trong khi giữ lại 85% hiệu năng
- Khả năng hội thoại theo thời gian thực với các mô hình cục bộ

### Bảo mật và quyền riêng tư

- Mọi hoạt động xử lý đều diễn ra cục bộ - không có dữ liệu nào được gửi lên đám mây
- Phù hợp với các ứng dụng nhạy cảm về quyền riêng tư (y tế, tài chính)
- Đáp ứng các yêu cầu về chủ quyền dữ liệu
- Foundry Local chạy hoàn toàn trên phần cứng cục bộ

## Nhận trợ giúp

### Tài liệu

- **README chính**: [README.md](README.md) - Tổng quan kho lưu trữ và lộ trình học tập
- **Hướng dẫn học tập**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Tài nguyên học tập và tiến độ
- **Hỗ trợ**: [SUPPORT.md](SUPPORT.md) - Cách nhận trợ giúp
- **Bảo mật**: [SECURITY.md](SECURITY.md) - Báo cáo vấn đề bảo mật

### Hỗ trợ cộng đồng

- **GitHub Issues**: [Báo cáo lỗi hoặc yêu cầu tính năng](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Đặt câu hỏi và chia sẻ ý tưởng](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Vấn đề kỹ thuật với Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Liên hệ

- **Những người duy trì**: Xem [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Vấn đề bảo mật**: Thực hiện quy trình công bố có trách nhiệm trong [SECURITY.md](SECURITY.md)
- **Hỗ trợ của Microsoft**: Để được hỗ trợ cho doanh nghiệp, hãy liên hệ dịch vụ khách hàng của Microsoft

### Tài nguyên bổ sung

- **Microsoft Learn**: [Lộ trình học tập về AI và Machine Learning](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Tài liệu Foundry Local**: [Tài liệu chính thức](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Ví dụ từ cộng đồng**: Xem [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) để tìm các đóng góp của cộng đồng

---

**Đây là kho lưu trữ giáo dục tập trung vào việc hướng dẫn phát triển AI biên. Hình thức đóng góp chính là cải thiện nội dung giáo dục và bổ sung/các ứng dụng mẫu nâng cao nhằm minh họa các khái niệm về AI biên.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->