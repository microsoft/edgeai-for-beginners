# Buổi 5: Xây dựng tác tử AI hỗ trợ nhanh bằng Foundry Local

## Tóm tắt

Thiết kế và điều phối các tác tử AI đa vai trò bằng môi trường chạy có độ trễ thấp, bảo vệ quyền riêng tư của Foundry Local. Bạn sẽ xác định vai trò của tác tử, chiến lược bộ nhớ, cách gọi công cụ và đồ thị thực thi. Buổi học giới thiệu các mẫu dựng khung có thể mở rộng bằng Chainlit hoặc LangGraph. Dự án khởi đầu mở rộng mẫu kiến trúc tác tử hiện có để bổ sung khả năng duy trì bộ nhớ và các điểm móc đánh giá.

## Mục tiêu học tập

- **Xác định vai trò**: Lời nhắc hệ thống và ranh giới năng lực
- **Triển khai bộ nhớ**: Ngắn hạn (hội thoại), dài hạn (vector / tệp), vùng nhớ tạm thời
- **Dựng khung quy trình**: Các bước tác tử tuần tự, phân nhánh và song song
- **Tích hợp công cụ**: Mẫu gọi công cụ hàm gọn nhẹ
- **Đánh giá**: Theo dõi dấu vết cơ bản và chấm kết quả theo tiêu chí

## Điều kiện tiên quyết

- Hoàn thành các buổi 1–4
- Python với `foundry-local-sdk`, `openai`, tùy chọn `chainlit`
- Các mô hình cục bộ đang chạy (ít nhất `qwen3-0.6b`)

### Đoạn cấu hình môi trường đa nền tảng

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Nếu chạy tác tử từ macOS và kết nối tới dịch vụ máy chủ Windows từ xa:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Luồng trình diễn (30 phút)

### 1. Xác định vai trò và bộ nhớ của tác tử (7 phút)

Tạo `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. Mẫu dựng khung CLI (3 phút)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Thêm lệnh gọi công cụ (7 phút)

Mở rộng bằng `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

Sửa đổi `agents_core.py` để hỗ trợ cú pháp công cụ đơn giản: người dùng viết `#tool:get_time` và tác tử đưa kết quả công cụ vào ngữ cảnh trước khi tạo nội dung.

### 4. Quy trình được điều phối (6 phút)

Tạo `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. Dự án khởi đầu: Mở rộng `05-agent-architecture` (7 phút)

Thêm:
1. Lớp bộ nhớ duy trì (ví dụ: nối thêm hội thoại theo định dạng JSON lines)
2. Tiêu chí đánh giá đơn giản: tính xác thực / độ rõ ràng / các chỗ giữ chỗ cho văn phong
3. Giao diện Chainlit tùy chọn (hai thẻ: hội thoại và dấu vết)
4. Máy trạng thái theo phong cách LangGraph tùy chọn (nếu thêm phần phụ thuộc) cho các quyết định phân nhánh

## Danh sách kiểm tra xác thực

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Kết quả mong đợi là đầu ra quy trình có cấu trúc cùng ghi chú về việc chèn công cụ.

## Tổng quan về chiến lược bộ nhớ

| Lớp | Mục đích | Ví dụ |
|-------|---------|---------|
| Ngắn hạn | Tính liên tục của hội thoại | N tin nhắn gần nhất |
| Theo tập | Ghi nhớ phiên | JSON cho mỗi phiên |
| Ngữ nghĩa | Truy xuất dài hạn | Kho vector chứa các bản tóm tắt |
| Vùng nhớ tạm | Các bước suy luận | Chuỗi suy luận nội tuyến (riêng tư) |

## Các điểm móc đánh giá (Mang tính khái niệm)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Khắc phục sự cố

| Vấn đề | Nguyên nhân | Cách giải quyết |
|-------|------|------------|
| Câu trả lời lặp lại | Cửa sổ ngữ cảnh quá lớn/nhỏ | Điều chỉnh tham số cửa sổ bộ nhớ |
| Công cụ không được gọi | Cú pháp sai | Dùng định dạng `#tool:tool_name` định dạng |
| Điều phối chậm | Nhiều mô hình khởi động nguội | Chạy trước các lời nhắc làm nóng |

## Tài liệu tham khảo

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (khái niệm tùy chọn): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Thời lượng buổi học**: 30 phút  
**Độ khó**: Nâng cao

## Kịch bản mẫu và liên kết với hội thảo

| Kịch bản hội thảo | Kịch bản | Mục tiêu | Lời nhắc ví dụ |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot nghiên cứu kiến thức tạo bản tóm tắt phù hợp với lãnh đạo | Quy trình gồm hai tác tử (nghiên cứu → biên tập trau chuốt) có thể dùng các mô hình riêng biệt | Giải thích vì sao suy luận biên quan trọng đối với việc tuân thủ. |
| (Mở rộng) `tools.py` khái niệm | Thêm công cụ ước tính thời gian và số token | Minh họa mẫu gọi công cụ gọn nhẹ | #công cụ:get_time |

### Câu chuyện kịch bản
Nhóm tài liệu tuân thủ cần các bản tóm lược nội bộ nhanh, dựa trên kiến thức cục bộ mà không gửi bản nháp tới dịch vụ đám mây. Tác tử nghiên cứu thu thập các gạch đầu dòng ngắn gọn, xác thực; tác tử biên tập viết lại để lãnh đạo dễ nắm bắt. Có thể gán các bí danh mô hình riêng biệt để tối ưu độ trễ (SLM nhanh) so với việc trau chuốt văn phong (chỉ dùng mô hình lớn hơn khi cần).

### Môi trường đa mô hình mẫu
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Cấu trúc dấu vết (Tùy chọn)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

Lưu từng bước vào tệp JSONL để chấm theo tiêu chí sau này.

### Các cải tiến tùy chọn

| Chủ đề | Cải tiến | Lợi ích | Phác thảo triển khai |
|-------|------------|---------|-----------------------|
| Vai trò đa mô hình | Các mô hình riêng cho từng tác tử (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Chuyên biệt hóa và tốc độ | Chọn bí danh từ biến môi trường, gọi `chat_once` bằng bí danh cho từng vai trò |
| Dấu vết có cấu trúc | Dấu vết JSON của từng thao tác(công cụ, đầu vào, độ trễ, số token) | Gỡ lỗi và đánh giá | Thêm dict vào danh sách; ghi `.jsonl` vào cuối |
| Duy trì bộ nhớ | Ngữ cảnh hội thoại có thể tải lại | Tính liên tục của phiên | Kết xuất `Agent.memory` vào `sessions/<ts>.json` |
| Danh mục công cụ | Khám phá công cụ linh hoạt | Khả năng mở rộng | Duy trì `TOOLS` dict và kiểm tra tên/mô tả |
| Thử lại và chờ lùi | Các chuỗi dài đáng tin cậy | Giảm lỗi nhất thời | Bọc `act` bằng try/except và thời gian chờ lũy thừa |
| Chấm điểm theo tiêu chí | Nhãn định tính tự động | Theo dõi cải tiến | Lượt nhắc thứ hai yêu cầu mô hình: "Chấm độ rõ ràng từ 1–5" |
| Bộ nhớ vector | Ghi nhớ ngữ nghĩa | Ngữ cảnh dài hạn phong phú | Nhúng bản tóm tắt, truy xuất top-k vào thông điệp hệ thống |
| Câu trả lời truyền trực tuyến | Cảm nhận phản hồi nhanh hơn | Cải thiện trải nghiệm người dùng | Dùng truyền trực tuyến khi khả dụng và xuất từng phần token |
| Kiểm thử xác định | Kiểm soát hồi quy | CI ổn định | Chạy với `temperature=0`, hạt giống lời nhắc cố định |
| Phân nhánh song song | Khám phá nhanh hơn | Thông lượng | Dùng `concurrent.futures` cho các bước tác tử độc lập |

#### Ví dụ bản ghi dấu vết

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Lời nhắc đánh giá đơn giản

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Lưu (`answer`, `rating`) các cặp để xây dựng biểu đồ chất lượng theo thời gian.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->