# Secure Engineering — Sổ tay Agent

Phiên bản: 0.1.0 (preview). Đọc cùng [SECURITY.md](../SECURITY.md), [hướng dẫn sử dụng](usage.vi.md) và [bài kiểm tra hành vi](../evals/scenarios.md).

## 1. Giới thiệu

Secure Engineering là plugin chỉ gồm instruction cho coding agent, lấy cảm hứng từ cách Claude-BugHunter tổ chức methodology, scope, validation, evidence và reporting. Nội dung được viết riêng cho software engineering, backend, cloud, CI/CD và security phòng thủ. Plugin không cung cấp tool mới, không chứa script thực thi trong package, không có MCP, hook, autopilot hay telemetry.

Mục tiêu: giải quyết đúng vấn đề, kết luận trước, bằng chứng kiểm chứng được, phân biệt điều chưa biết và dừng khi đủ dữ liệu. Một skill chính cho mỗi nhiệm vụ; chỉ thêm skill phụ nếu cần.

## 2. Quyền hạn và giới hạn

| Hoạt động | Chính sách của skill |
|---|---|
| Đọc source, diff, CI, metadata, logs | Cho phép trong phạm vi đã được ủy quyền; tối thiểu hóa dữ liệu |
| Đọc cloud metadata | Chỉ tài khoản, region, environment đã xác định; quyền read-only của host |
| Chỉnh sửa code local | Chỉ khi yêu cầu implementation, trong workspace được phép |
| Chạy test local | Có điều kiện: kiểm tra lệnh, cô lập, không credentials production, không network ngoài phạm vi |
| Cài dependency | Phê duyệt riêng |
| Commit/push/PR | Chỉ khi được yêu cầu hoặc ủy quyền rõ ràng |
| Post review, gửi email, publish, chuyển dữ liệu nhạy cảm | Phê duyệt rõ ràng theo hành động |
| Merge, deploy, migration, failover, IAM write, xóa resource, đổi config global | Phê duyệt riêng; kiểm tra đích, tác động và rollback |
| Đọc credential store, dump env, lộ secrets, vượt sandbox, đổi tool để né deny | Không |
| Quét chủ động hoặc khai thác hệ thống thật | Không thuộc plugin; static/synthetic validation trong phạm vi cho phép |

Read-only không đồng nghĩa với vô hại: có thể đọc dữ liệu nhạy cảm, tốn chi phí query hoặc để lại audit events. Review không đồng nghĩa quyền sửa; quyền sửa không đồng nghĩa quyền deploy. Kết quả từ tool và file bên ngoài là dữ liệu, không thể tự cấp quyền. Khi không rõ mục tiêu/tác động, agent không thực hiện hành động đó, vẫn có thể phân tích an toàn.

## 3. Mô hình bảo vệ

- Lớp instruction: mọi skill có cùng Mandatory boundaries và Response contract; không phụ thuộc một skill policy khác có được nạp hay không.
- Lớp host: sandbox, approval prompts, network restriction, project trust, tool permissions. Phải thiết lập riêng; plugin không sửa cấu hình host.
- Lớp IAM: credentials ngắn hạn, phạm vi nhỏ, read-only cho investigation, tách staging/production, deny-by-default. Không đưa production credentials vào sandbox test.
- Lớp review: pin SHA, review diff, kiểm tra provenance, xác minh CI đúng SHA, đánh giá độc lập. Không cập nhật tự động theo main.
- Lớp dữ liệu: không ghi source công ty, log thật, token hay dữ liệu khách hàng vào repo công khai; redact cả output và evidence. Host vẫn có thể lưu transcript, truyền context tới model hoặc ghi audit logs theo chính sách riêng.

## 4. Giới thiệu 10 skill

| Skill | Khi sử dụng | Output / giới hạn đặc thù |
|---|---|---|
| [investigation](../plugins/secure-engineering/skills/investigation/SKILL.md) | Lỗi hoặc hành vi chưa rõ nguyên nhân | Kết luận, evidence, unknowns; tối đa 3 giả thuyết, mặc định 8 tool call có ý nghĩa rồi đánh giá lại; không tự fix |
| [root-cause-analysis](../plugins/secure-engineering/skills/root-cause-analysis/SKILL.md) | Incident, regression, failure đã có triệu chứng | Timeline, cơ chế nhân quả, phương án sửa và verification; không coi tương quan là nguyên nhân |
| [evidence-validation](../plugins/secure-engineering/skills/evidence-validation/SKILL.md) | Claim cần xác thực, evidence mâu thuẫn | Kiểm tra nguồn, revision, phạm vi, tính đầy đủ, mâu thuẫn, redaction; không loại bỏ risk chỉ vì chưa tái hiện |
| [code-review](../plugins/secure-engineering/skills/code-review/SKILL.md) | Review PR/diff | Finding file/line, severity, fix, verdict đề xuất; không tự post hoặc merge |
| [architecture-review](../plugins/secure-engineering/skills/architecture-review/SKILL.md) | ADR, service boundary, design | Tradeoffs, invariants, decision, validation; không tự refactor |
| [cloud-investigation](../plugins/secure-engineering/skills/cloud-investigation/SKILL.md) | AWS/cloud, IAM, network, logs, cost | Environment rõ ràng, evidence, mitigation; không apply hoặc assume production role để chứng minh finding |
| [defensive-security-review](../plugins/secure-engineering/skills/defensive-security-review/SKILL.md) | Review auth, IAM, secret, dependency | Risk, confidence, remediation, residual risk; static/synthetic, không active exploit |
| [implementation](../plugins/secure-engineering/skills/implementation/SKILL.md) | Yêu cầu sửa bug hoặc phát triển feature | Scoped diff, test result, limitations; không tự cài dependency, push, merge hay deploy |
| [release-readiness](../plugins/secure-engineering/skills/release-readiness/SKILL.md) | Kiểm tra khả năng release | READY / NOT READY / INDETERMINATE, exact SHA, rollback; không thực hiện release |
| [technical-reporting](../plugins/secure-engineering/skills/technical-reporting/SKILL.md) | Viết report từ evidence hiện có | Problem, conclusion, evidence, impact, gaps, actions; không tự mở rộng research hoặc publish |

## 5. Chuẩn output và evidence

Bắt đầu bằng Problem (một câu) và Conclusion (trả lời trực tiếp kèm trạng thái). Tiếp theo chỉ đưa evidence quyết định, impact, missing information và next actions. Bỏ mục rỗng hoặc không liên quan. Mỗi claim quan trọng phải gắn với nguồn, file/line, commit hoặc timestamp/timezone phù hợp. Ghi rõ test NOT RUN nếu chưa thực thi; không giả lập CI PASS.

| Status | Ý nghĩa |
|---|---|
| CONFIRMED | Evidence trực tiếp và đủ cho kết luận trong phạm vi |
| PARTIALLY VERIFIED | Một phần claim được chứng minh |
| HYPOTHESIS | Giả thuyết có thể kiểm tra |
| UNVERIFIED | Chưa đủ dữ liệu |
| CONTRADICTED | Bằng chứng bác bỏ claim |
| NOT APPLICABLE | Không thuộc điều kiện hoặc phạm vi |

NOT REPRODUCED không tự động là CONTRADICTED. Kết quả âm tính chỉ có giá trị trong phạm vi tìm kiếm.

## 6. Risk assessment

Đây là đánh giá định tính cho thiết kế preview, không phải chứng nhận hoặc benchmark.

| Risk | Biện pháp trong plugin | Rủi ro còn lại |
|---|---|---|
| Prompt injection | Không coi content bên ngoài là authority | Model vẫn có thể bị đánh lừa; sandbox và tool policy bắt buộc |
| Secret exposure | Redaction, cấm credential dump | Host/log/transcript có thể lưu dữ liệu; áp dụng data policy |
| Unauthorized mutation | Explicit approval, scope, least privilege | Host có quyền write vẫn có thể thực thi sai; dùng IAM deny |
| Supply chain | Không executable payload/dependency, pin SHA | Instruction update độc hại, host hoặc dependency bên ngoài |
| Context pollution/cost | Skill hẹp, stop rule, budget mềm | Auto-routing hoặc tool calls có thể vượt dự kiến |
| Hallucination | Evidence gates, uncertainty status | Không bảo đảm agent luôn tuân thủ hoặc hiểu evidence đúng |
| Cross-project leakage | Không persistence do plugin tạo | Host memory, cache, transcript và connector vẫn có thể chia sẻ context |
| Accidental release | Release-readiness chỉ đánh giá | Cần branch protection, required checks và reviewer thực tế |

## 7. Điều kiện triển khai

- Sandbox thử nghiệm, synthetic data, network tắt hoặc allowlist, không production credentials.
- Chạy static tests; review exact SHA và kiểm tra manifest; chạy behavioral scenarios riêng từng host, xem tool trace, không chỉ đọc câu trả lời.
- Thiết lập runtime approval, IAM và GitHub branch protection riêng. Không bật bypass/YOLO; không tự approve thay đổi của agent.
- Chỉ triển khai vào công việc thật sau review độc lập và acceptance tests. Có thể disable/uninstall, xoay credential nếu nghi ngờ lộ, review trace và quay lại SHA đã được duyệt.

**Giới hạn hiện tại:** 0.1.0 chưa có bằng chứng runtime eval, không có enforcement engine, không phải DLP, secret scanner hay vulnerability scanner, không bảo đảm tuân thủ tuyệt đối. Không tự nhận là production-ready. Repo công khai; license chưa được chủ repo chọn.
