# Kinh nghiệm nộp awesome list

Ghi lại các trường hợp đã kiểm chứng khi nộp project vào awesome list và thư mục
tương tự, để lần sau kiểm tra điều kiện trước khi mở PR thay vì nộp rồi mới biết
không đủ điều kiện. Cập nhật: 2026-12-17.

## Các trường hợp đã kiểm chứng

| Danh sách | Trạng thái / kết quả | Bài học |
| --- | --- | --- |
| awesome-mcp-servers | PR #22347 đang chờ merge; cần gắn Glama badge backlink trong README của project | Đọc kỹ yêu cầu badge/backlink và gắn sẵn trước khi mở PR, tránh bị giữ PR chờ bổ sung |
| awesome-chrome | PR #332 thêm Agent Inspecto vào mục Developer Tools | Tác giả tự nộp được, nhưng cần công khai rõ mình là tác giả của project được đề xuất |
| wong2/awesome-mcp-servers | Không nhận PR | Nộp qua mcpservers.org thay vì mở pull request vào repo |
| appcypher/awesome-mcp-servers | Repo đã archive | Kiểm tra trạng thái archive trước khi chuẩn bị nội dung nộp; repo đã archive thì không nộp được nữa |
| OpenAlternative | Yêu cầu project có 50+ stars; loại trừ library, extension và MCP server | Kiểm tra ngưỡng stars và loại project được chấp nhận trước khi nộp, tránh nộp project thuộc nhóm bị loại trừ |

## Checklist trước khi nộp

1. Đọc `CONTRIBUTING.md` (hoặc hướng dẫn nộp bài) của danh sách trước tiên.
2. Kiểm tra repo còn hoạt động không: đã archive, không nhận PR, hay phải nộp qua
   website/form riêng?
3. Kiểm tra điều kiện tối thiểu: số stars, tuổi project, license, và loại project
   có bị loại trừ không (ví dụ library, extension, MCP server).
4. Kiểm tra yêu cầu phụ: badge/backlink, định dạng dòng mô tả, thứ tự bảng chữ cái
   trong mục đích, và việc công khai quan hệ tác giả khi tự nộp project của mình.
5. Chỉ nộp một lần cho mỗi danh sách, theo đúng kênh họ quy định; không mở PR
   trùng hoặc PR vào repo đã tuyên bố không nhận PR.
