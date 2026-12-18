# Ví dụ trò chuyện trên Windows 11 - Foundry Local

Ví dụ Electron này cung cấp một giao diện trò chuyện nhỏ trên máy tính cho mô hình chạy
trên máy của bạn. Electron kết hợp giao diện web với ứng dụng máy tính.
Hãy bắt đầu tại đây để tìm hiểu cách tải mô hình, gửi yêu cầu trò chuyện và sử dụng cầu nối hạn chế
giữa giao diện và tiến trình chính của ứng dụng.

Ví dụ sử dụng Foundry Local JavaScript SDK **2.5.0**. Ứng dụng khởi động
dịch vụ HTTP cục bộ tùy chọn của SDK và gửi các yêu cầu tương thích với OpenAI bằng **ID mô hình
đã phân giải**, chứ không phải bí danh trong danh mục. Ứng dụng không dùng mô hình đám mây hay yêu cầu khóa đám mây.

## Điều kiện tiên quyết

Sử dụng Windows 11 trên phần cứng x64 hoặc ARM64, với ít nhất 8 GB RAM và 10 GB
dung lượng lưu trữ trống. Các mô hình lớn hơn cần nhiều bộ nhớ hơn. Cần kết nối Internet để cài đặt
các phần phụ thuộc và tải mô hình; câu trả lời được tạo cục bộ.

Cài đặt [Node.js 26 LTS](https://nodejs.org/en/download) cùng npm **11.21.3 trở lên**,
và Git. Node.js 26.15.0 và npm 11.21.3 đã được dùng để thực hiện các kiểm tra bên dưới. Gói này
hỗ trợ Node.js 22.12 trở lên, nhưng hãy dùng bản LTS còn được hỗ trợ thay vì bản
đã hết vòng đời hỗ trợ. Electron là phần phụ thuộc của dự án, nên bạn không cần cài đặt
Electron toàn cục.

Để kiểm tra danh mục tùy chọn bằng dòng lệnh, hãy cài đặt Foundry Local **2.5.0**
theo hướng dẫn tại [Foundry Local](https://foundrylocal.ai).
Ứng dụng sử dụng trình quản lý SDK riêng; việc khởi động một máy chủ CLI riêng
không cấu hình điểm cuối của ứng dụng.

## Thiết lập và chạy

Mở PowerShell trong kho lưu trữ đã sao chép, rồi chuyển đến thư mục của ví dụ.
Tiếp tục chạy các lệnh trong thư mục này để chúng sử dụng manifest của ví dụ.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` cài đặt các phiên bản phần phụ thuộc chính xác trong `package-lock.json`.
Manifest cũng ghi nhận việc phê duyệt tập lệnh cài đặt native của Foundry Local đã được xem xét
cho các bản npm gần đây. Ví dụ này tạo trình cài đặt NSIS và
tệp thực thi di động, nên không cần các gói trình cài đặt Squirrel của electron-builder.
Tệp `.npmrc` của ví dụ đặt `legacy-peer-deps=true`, ngăn npm tự động cài đặt
các gói phụ thuộc ngang hàng không sử dụng đó. Hãy chạy các lệnh npm từ thư mục này
để npm sử dụng thiết lập đó.

Lần khởi chạy đầu tiên tải xuống và nạp `qwen3-0.6b` trước khi mở cửa sổ.
Quá trình này có thể mất vài phút. Các mục trong danh mục phụ thuộc vào phần cứng của bạn
và có thể thay đổi; một mô hình cục bộ được liệt kê không đảm bảo bất kỳ chính sách vòng đời
hay ngừng hỗ trợ nào của dịch vụ đám mây.

Chọn **Mô hình cục bộ** và **Tải mô hình** để đổi mô hình. Nhập câu hỏi và
chọn **Gửi tin nhắn**. Câu trả lời xuất hiện khi quá trình tạo hoàn tất (giao diện này
không truyền token theo luồng). **Cuộc trò chuyện mới** xóa ngữ cảnh trò chuyện hiện tại.
Việc đổi mô hình cũng bắt đầu một cuộc trò chuyện mới.

### Phiên bản các phần phụ thuộc

Lockfile ghi lại các phiên bản đã kiểm thử bên dưới (kiểm tra ngày 13 tháng 12 năm 2026).
Electron và OpenAI dùng dải phiên bản dấu mũ trong manifest, cho phép cập nhật trong
cùng phiên bản chính khi bạn chủ động cập nhật lockfile. `npm ci`
tiếp tục sử dụng các phiên bản đã kiểm thử.

| Gói | Phiên bản đã kiểm thử | Bản phát hành GA mới nhất đã kiểm tra |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Các bản GA mới nhất Electron 45.7.0 và OpenAI 7.74.0 chưa được
xác thực với ví dụ này. Không cần gói bản xem trước nào. Ứng dụng sử dụng
hàm tích hợp sẵn của Node.js `crypto.randomUUID()` thay vì một phần phụ thuộc UUID riêng.

## Cách các thành phần của ví dụ phối hợp

Renderer là trang web hiển thị trong Electron. Nó không thể truy cập trực tiếp Node.js hay
mô hình. Tập lệnh preload cung cấp một số phương thức
giao tiếp liên tiến trình (IPC) để trang có thể yêu cầu tải mô hình và trò chuyện.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

SDK phân giải bí danh trong danh mục, tải xuống và nạp mô hình đã chọn, rồi
khởi động dịch vụ web tích hợp. Tiến trình chính truyền `model.id` cho client
OpenAI. Các handle của mô hình vẫn nằm trong tiến trình chính; chỉ thông tin mô hình
có thể tuần tự hóa mới được truyền qua cầu nối IPC.

OpenAI SDK vẫn hỗ trợ `chat.completions.create()`, phù hợp với điểm cuối
của Foundry Local `/v1/chat/completions` . Việc cập nhật client không yêu cầu
chuyển ví dụ này sang API đám mây. `electron-store` hiện cung cấp một
export mặc định dưới dạng mô-đun ES, được truy cập bằng `.default` từ tiến trình chính CommonJS.

## Phát triển và đóng gói

Sử dụng chế độ phát triển để mở công cụ dành cho nhà phát triển của Electron. Các bài kiểm thử đơn vị dùng
trình chạy kiểm thử tích hợp của Node.js và không yêu cầu framework kiểm thử riêng.

```powershell
npm run dev
npm test
npm run test:smoke
```

Bài kiểm thử khói mở ứng dụng thực với hồ sơ cài đặt tạm thời,
nạp SDK native, kiểm tra danh mục và cầu nối preload, rồi thoát. Bài kiểm thử
không tải mô hình hay tạo câu trả lời và không thay đổi các cuộc trò chuyện
đã lưu. Các bài kiểm thử đơn vị cũng gửi một yêu cầu OpenAI SDK thực đến máy chủ
kiểm thử cục bộ; phép kiểm tra đó không phải kiểm thử suy luận mô hình. Không có
lệnh lint JavaScript nào được cấu hình.

Hãy build trên Windows cho các đích Windows, sử dụng cùng kiến trúc với
máy đã cài đặt các phần phụ thuộc (x64 trên x64, ARM64 trên ARM64). Bước
cài đặt của SDK chuẩn bị các thư viện native cho máy đó; không dùng lại
`node_modules` thư mục này cho kiến trúc khác. Biểu tượng Electron mặc định được sử dụng;
không cần biểu tượng tùy chỉnh hay tài nguyên trình cài đặt. Kho lưu trữ ứng dụng của Electron
(ASAR) được tắt trong ví dụ này để đường dẫn thư viện native của SDK trỏ đến
các tệp thực trên ổ đĩa.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Đầu ra của trình cài đặt không được ký, và ví dụ dành cho mục đích học tập này không có
dịch vụ phát hành bản cập nhật hay phần phụ thuộc cập nhật tự động. Đây không phải là
ứng dụng sẵn sàng cho môi trường sản xuất.

Trên Windows 11 x64, quá trình cài đặt sạch, cả 10 bài kiểm thử đơn vị/API, bài kiểm thử khói Electron,
điểm cuối HTTP `/v1/models` native, bản build chưa đóng gói và cả hai kiểu đóng gói NSIS
và di động đều thành công. Sau khi cập nhật phần phụ thuộc của công cụ build như mô tả
bên dưới, quá trình cài đặt sạch, các bài kiểm thử đơn vị/API, bài kiểm thử khói, bản build chưa đóng gói
và cả hai kiểu đóng gói NSIS và di động đều thành công lần nữa. Bản build chưa đóng gói
chứa cùng các tệp như trước khi cập nhật. Việc tải mô hình và suy luận
trò chuyện, cài đặt tệp thực thi được tạo ra và hoạt động trên ARM64 chưa
được xác thực.

### Ghi đè phần phụ thuộc của công cụ build

electron-builder 26.18.1, bản ổn định mới nhất, phụ thuộc vào các phiên bản của
`tar`, `glob` và `minimatch` có các cảnh báo bảo mật đã biết. Các gói này chỉ
được công cụ build sử dụng, không được ứng dụng đang chạy sử dụng. Trường `overrides` trong
tệp `package.json` chuyển builder sang các phiên bản mới hơn mà phiên bản chính tiếp theo của electron-builder
đã sử dụng:

| Ghi đè | Tác dụng |
| --- | --- |
| `@electron/asar` `^4.3.4` | Thay thế `glob` 7 bằng `glob` 14.0.6 trở lên |
| `@electron/universal` `^3.0.6` | Sử dụng ASAR 4; chỉ cần cho các bản build universal trên macOS |
| `minimatch` `^11.0.8` cho `app-builder-lib` | Thay thế thành phần của builder: `minimatch` 10 |
| `tar` `^8.0.2` cho `app-builder-lib` | Builder giải nén các công cụ build đã tải xuống bằng `tar` |

Mục `node-gyp` giữ `node-gyp` ở phiên bản `tar` 7. node-gyp 12.4.0, mà
`@electron/rebuild` 4.2.1 sử dụng, không thể tải các header Node.js bằng `tar` 8.
node-gyp 13.2.0 bổ sung hỗ trợ `tar` 8. Khi phiên bản đó có sẵn, hãy thêm một
`node-gyp` `^13.2.0` ghi đè, xóa mục `tar` 7 và nâng dải phiên bản
`engines.node` để khớp với node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Ví dụ này sử dụng các thư viện native được build sẵn, nên quá trình đóng gói không chạy node-gyp.

Chạy `npm audit` để kiểm tra các cảnh báo bảo mật của phần phụ thuộc. Vào ngày 13 tháng 12 năm 2026,
bản kiểm tra đầy đủ báo cáo **1 vấn đề mức cao** : `tar` 7.5.24, chỉ được `node-gyp`
sử dụng thông qua `@electron/rebuild`. `npm audit --omit=dev` báo cáo **không có vấn đề nào**. Đừng
chạy `npm audit fix --force` một cách mù quáng: lệnh này có thể thay đổi bộ công cụ đã kiểm thử.

## Khắc phục sự cố và lưu trữ dữ liệu

Nếu khởi động thất bại, ứng dụng sẽ hiển thị hộp thoại lỗi. Hãy kiểm tra thông báo,
dung lượng ổ đĩa còn trống, kết nối mạng cho lần tải xuống đầu tiên và
danh mục mô hình. Bạn có thể xem các bí danh có sẵn bằng `foundry model list` nếu đã cài đặt
CLI tùy chọn. Nếu bí danh mặc định không khả dụng, hãy cập nhật giá trị
`model` mặc định trong `electron.js` trước lần khởi chạy đầu tiên.

Cài đặt và lịch sử trò chuyện được `electron-store` lưu trong thư mục dữ liệu ứng dụng
theo từng người dùng của Electron. Dữ liệu lưu trữ này **không được mã hóa**. Khi đóng
ứng dụng, mô hình hiện tại được dỡ bỏ và trình quản lý SDK được giải phóng.
Không nhập thông tin nhạy cảm vào ví dụ dành cho mục đích học tập này.

Nếu bạn đã chạy phiên bản cũ hơn, việc thay đổi giá trị mặc định trong mã nguồn không
thay thế lựa chọn mô hình đã lưu. Khi ứng dụng đã đóng, hãy sao lưu và xóa
tệp `config.json` của ứng dụng khỏi thư mục `Foundry Local Chat` hoặc
`foundry-local-chat-windows11` nằm trong `%APPDATA%` để đặt lại cài đặt
và lịch sử. Tên thư mục chính xác phụ thuộc vào cách Electron được khởi chạy.

Chuyển sang đám mây, xuất cuộc trò chuyện, hiệu ứng Mica, cập nhật tự động và
kiểm thử đầu cuối chưa được triển khai hoặc cấu hình trong ví dụ này.
Chính sách bảo mật nội dung của ứng dụng chặn kết nối mạng từ renderer; các yêu cầu đến mô hình
chỉ được thực hiện bởi tiến trình chính.

## Tiếp tục tìm hiểu

Khám phá [ví dụ 09](../09/README.md) về điều phối đa tác tử hoặc
[ví dụ 10](../10/README.md) về tích hợp công cụ. Để tìm hiểu các API của SDK, hãy xem
[tài liệu Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->