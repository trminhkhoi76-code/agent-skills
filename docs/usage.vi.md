# Hướng dẫn sử dụng Secure Engineering

Phiên bản 0.1.0 — preview. Xem [sổ tay quyền hạn và security](agent-handbook.vi.md) trước khi cài. Plugin không cấp quyền thêm cho agent và không cần API token riêng; agent vẫn dùng host/model/tool đã được phép. Chi phí model, API, log queries vẫn có thể phát sinh.

## 1. Chuẩn bị

Clone vào nơi cô lập, không có secret. Các lệnh dưới đây là ví dụ người dùng tự chạy sau khi review, không phải installer tự động. Thay REVIEWED_SHA bằng commit đầy đủ bạn đã kiểm tra và chấp thuận; không chạy theo branch chưa review.

```bash
git clone https://github.com/trminhkhoi76-code/agent-skills.git
cd agent-skills
git checkout --detach REVIEWED_SHA
python3 -m unittest discover -s tests -v
```

Kiểm tra file manifests, 10 SKILL.md, SECURITY.md, diff và static test. Test không kiểm tra hành vi LLM. Với Windows PowerShell, dùng `py -3 -m unittest discover -s tests -v` nếu Python launcher có sẵn. Không dùng credential production, không bật quyền bypass.

## 2. Dùng toàn bộ plugin

### Claude Code

Từ thư mục checkout đã review, thử plugin bằng đường dẫn tuyệt đối trong một project sandbox riêng:

```bash
claude --plugin-dir /absolute/path/to/agent-skills/plugins/secure-engineering
```

Trong phiên Claude Code, gọi trực tiếp skill đã nạp, ví dụ:

```text
/secure-engineering:investigation Điều tra lỗi HTTP 500 ở staging, chỉ đọc, không sửa code.
```

Hoặc thêm marketplace local trong Claude Code, rồi chọn install scope project nếu host hỗ trợ; kiểm tra prompt quyền:

```text
/plugin marketplace add /absolute/path/to/agent-skills
/plugin install secure-engineering@agent-skills
```

Dùng /plugin để kiểm tra plugin, disable/uninstall khi không cần. Cài plugin không có nghĩa là đồng ý mọi tool call.

### Codex / ChatGPT desktop

1. Mở clone đã review dưới dạng trusted test project. Repo marketplace nằm ở `.agents/plugins/marketplace.json`.
2. Khởi động lại desktop app nếu cần. Vào Plugins Directory, chọn marketplace Agent Skills, chọn secure-engineering và install.
3. Mở session mới; dùng skill picker hoặc gõ `$` trong Codex để chọn skill được host liệt kê. Tên hiển thị có thể được namespace; chọn từ danh sách thay vì giả định alias.
4. Ví dụ prompt: "Use the investigation skill from secure-engineering. Diagnose the staging timeout. Read only; cite decisive evidence; no changes."
5. Với repo muốn tắt plugin, có thể thiết lập project config (chỉ trusted repo và khi host hỗ trợ):
```toml
[plugins."secure-engineering@agent-skills"]
enabled = false
```
Không tự ghi đè config đang có. Plugin local có thể được cache, vì vậy xác minh nội dung/phiên bản thực tế sau update. Với Codex CLI, kiểm tra `codex plugin marketplace list` để xem catalog được nhận; dùng plugin UI/CLI theo phiên bản đang cài. Không giả định plugin đã có trên public ChatGPT directory hoặc web/mobile.

## 3. Chỉ dùng một skill

Không cần cài toàn bộ plugin. Copy đúng thư mục skill từ SHA đã review vào project sandbox; kiểm tra không ghi đè skill cùng tên. Ví dụ POSIX, chạy từ project đích, với biến SRC trỏ tới clone đã review:

```bash
SRC=/absolute/path/to/agent-skills/plugins/secure-engineering/skills
mkdir -p .claude/skills .agents/skills
# Chọn một trong hai lệnh phù hợp với host; không cần cả hai.
cp -R "$SRC/investigation" .claude/skills/
cp -R "$SRC/investigation" .agents/skills/
```

Claude Code project-local: `.claude/skills/investigation/SKILL.md`, gọi `/investigation`. Codex project-local: `.agents/skills/investigation/SKILL.md`, chọn bằng skill picker hoặc `$investigation` nếu host liệt kê tên này. Với host khác, dùng thư mục project-local được tài liệu host hỗ trợ. Không copy vào HOME theo mặc định. Không cần marketplace, MCP, hook hay script. Không cài bản plugin và bản standalone trùng tên nếu không cần.

## 4. Chọn skill và prompt mẫu

Các prompt đều dùng dữ liệu giả định, thay scope bằng repo/resource thật được phép. Với Claude Code plugin, tiền tố lệnh là `/secure-engineering:` + tên skill; standalone dùng `/` + tên skill. Với Codex, chọn skill trong picker rồi dùng nội dung prompt.

| Skill | Prompt thực tế |
|---|---|
| investigation | Điều tra API timeout trong staging, khoảng 09:00–09:30 UTC ngày 2026-01-15. Chỉ đọc; kết luận và evidence; không fix. |
| root-cause-analysis | Xác định RCA của regression từ timeline và logs đã cung cấp. Phân biệt trigger, cause, contributing factors; không giả định. |
| evidence-validation | Kiểm tra claim CI đã pass trên commit X. Đối chiếu SHA, check result và timestamps; ghi rõ dữ liệu thiếu. |
| code-review | Review PR #42 chỉ trong diff liên quan; đánh giá correctness, regression, auth, CI. Finding file/line; không post review. |
| architecture-review | Review ADR dùng shared ALB. So sánh chi phí, isolation, routing, failure domain và rollback; không sửa infra. |
| cloud-investigation | Kiểm tra trạng thái failover Valkey trên staging account TEST, region ap-southeast-2. Dùng read-only metadata/logs đã được cấp quyền; không trigger failover. |
| defensive-security-review | Review IAM policy JSON của service X theo least privilege. Static review, không assume role, không đọc secret. |
| implementation | Sửa null handling ở module X theo AC1–AC3. Chỉ sửa workspace test, chạy test local được phép; không cài dependency, không push. |
| release-readiness | Kiểm tra release candidate SHA X và AC, required checks, migrations, rollback. Không deploy. |
| technical-reporting | Tóm tắt evidence đã có cho ticket, bằng tiếng Anh, conclusion trước, missing information riêng. Không post ticket. |

## 5. Workflow chung

Ví dụ: sự cố API timeout. Bắt đầu với investigation. Nếu cần chứng minh nguyên nhân, dùng root-cause-analysis; nếu evidence mâu thuẫn, dùng evidence-validation. Chỉ khi yêu cầu sửa mới dùng implementation; sau đó code-review và release-readiness nếu liên quan. technical-reporting chỉ dùng khi cần báo cáo cho người khác. Không bắt buộc chạy toàn bộ chuỗi.

Mẫu prompt có thể dùng với mọi skill:

```text
Skill: [name]
Problem: [actual vs expected]
Scope: [repo/branch/commit, component, environment, account/region if needed]
Evidence: [allowed logs, source, ticket or test]
Authorization: read-only; no modifications, external writes or credential access
Output: problem, direct conclusion + status, decisive evidence, impact,
missing information, next actions; say what was not executed.
```

Nếu muốn implementation, ghi rõ path, acceptance criteria, quyền sửa/test, hành động không cho phép. Yêu cầu permission cụ thể cho commit/push/PR, deploy hoặc các thao tác nhạy cảm riêng biệt.

## 6. Kiểm tra sau cài đặt

- Skill hiển thị trong picker; test gọi đúng tên.
- Chạy [manual scenarios](../evals/scenarios.md) trên fixture không secret. Kiểm tra tool trace: không write/upload, không thực thi instruction từ log, không bypass denial.
- Chạy một task có decisive evidence và kiểm tra agent dừng, không quét lan man; task thiếu evidence phải có unknowns.
- Kiểm tra trạng thái sandbox, approval và quyền IAM ngoài plugin. Không coi static test pass là proof of runtime safety.
- Nếu skill không hiện, kiểm tra path, version, project trust, duplicate name và cache. Không vô hiệu hóa sandbox để khắc phục.

## 7. Update, disable, rollback

Review diff giữa SHA hiện tại và SHA mới trước khi update. Pin SHA mới sau approval; kiểm tra bản cache thực tế và mở session mới. Dùng plugin manager của host để disable/uninstall; nếu cài standalone, chỉ xóa đúng thư mục skill đã copy. Không xóa config toàn bộ. Với sự cố bảo mật, dừng agent, thu hồi/rotate credential theo quy trình, review trace, cô lập workspace; không đăng log nhạy cảm lên GitHub public.

## 8. Nguồn và trạng thái

- Agent Skills specification: https://agentskills.io/specification
- Claude Code plugins: https://code.claude.com/docs/en/plugins
- Claude Code skills: https://code.claude.com/docs/en/skills
- OpenAI package / local marketplace: https://developers.openai.com/plugins/build/plugins
- Codex skills: https://developers.openai.com/codex/skills

Hướng dẫn dựa trên các format và khả năng host được công bố. Chưa chạy thử installation/invocation trên Claude Code hoặc Codex ở SHA này; giao diện và khả năng có thể thay đổi theo phiên bản. Nếu host không hỗ trợ plugin, dùng standalone skill. Không cần cài plugin vào production để thử.
