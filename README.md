# cheapmesh-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract về
**SLMesh — khi nào lưới mô hình ngôn ngữ nhỏ đáng tiền hơn một
classifier rẻ** (arXiv:2612.45058, Vivek Kumar Singh, nộp 28/12/2026).
Chỉ đọc abstract chính thức; repo này **không** tái lập SLMesh,
classifier hay mô hình nào. Mọi mô hình đồ chơi đều ghi rõ là đồ chơi.

## Bối cảnh từ abstract

- TF-IDF classifier trả lời khi tự tin, mô hình 7B/8B prompted (không
  tune) trả lời phần còn lại. Ba nhiệm vụ: banking intents, weakness
  classes cho báo cáo lỗ hổng (CVE), licence categories. Với hàng nghìn
  nhãn, classifier là đủ.
- Đánh giá định trước: lưới không thắng classifier ở cả ba nhiệm vụ
  (reward gain **+0,0010, -0,0002 và 0**); classifier cũng là node rẻ
  nhất nên mọi lưới có escalate đều không đạt bar của tác giả. Oracle
  chọn node có ích, nhưng mô hình lớn chỉ sửa **32-44%** lỗi của
  classifier. Learned gate + prompt giàu hơn, thử sau trên **800 CVE**
  development, không đổi kết quả. Với **300 nhãn**, mô hình lớn có giúp
  accuracy (không cho số).
- Follow-up thăm dò: encoder rẻ shortlist **5 nhãn**, 7B chọn — banking
  accuracy **0,746 → 0,788**, trả chi phí 7B trên mọi item. Plain
  retrieval cũng vậy (**0,790**); trên CVE mới, TF-IDF shortlist tốt
  nhất (**0,622** so với **0,579** và **0,533**).
- Guarded retraining trượt bài kiểm tra: đa số guard rows đã train mô
  hình live, rerun post-hoc với held-out rows vẫn ship **hai phiên bản
  có hại**. Thêm text ép **4,4%** và **0,8%** request sang node mạnh.

Abstract không nêu: cỡ mẫu từng nhiệm vụ/accuracy, accuracy tuyệt đối
của classifier trong đánh giá định trước, tỉ lệ escalate, chi phí từng
node, định nghĩa reward/bar, số phiên bản retraining đã thử, số liệu
300 nhãn, hay hai tỉ lệ 4,4%/0,8% thuộc điều kiện nào.

## Phát hiện

- **Gain định trước gần như bằng không theo mọi cách gộp:** tổng ba
  gain = 0,0008, trung bình **1/3750 ≈ 0,000267**, spread 0,0012. Chỉ
  1/3 nhiệm vụ dương, và gain dương lớn gấp đúng 5 lần độ lớn gain âm.
  Lưu ý đọc: +0,0010 là thắng trên reward, nên "không thắng ở cả ba"
  chỉ đúng sau khi tính bar chi phí — abstract không cho định nghĩa
  reward/bar để tự kiểm chứng ngưỡng đó.
- **Trần oracle bị chặn bởi tỉ lệ sửa lỗi:** 56-68% lỗi classifier
  không được mô hình lớn sửa. Đồ chơi: gain oracle = tỉ lệ lỗi × tỉ lệ
  sửa, nên classifier lỗi 10% thì oracle chỉ cộng 3,2-4,4 điểm, lỗi
  25% cộng 8,0-11,0 điểm — và đó là trần khi gate hoàn hảo, trong khi
  gain lưới thật đo được ~0. Khoảng cách giữa trần oracle và gain thật
  là phần gate/escalation làm mất, nhưng abstract không cho tỉ lệ
  escalate để phân rã.
- **Banking: 7B trên mọi item mua 42 đáp án đúng thêm mỗi 1.000 item**
  (0,746 → 0,788, cắt 21/127 ≈ 16,54% lỗi; ≈23,81 lượt 7B cho mỗi đáp
  án đúng thêm so với baseline). Plain retrieval đạt 0,790 — hơn đúng
  0,002 (2 item/1.000; lỗi thấp hơn tương đối 1/106 ≈ 0,94%) mà không
  cần 7B chọn. Khoảng làm tròn 3 chữ số của 0,788 và 0,790 không chạm
  nhau (cách nhau ít nhất 0,001), nhưng cỡ mẫu không nêu: chênh 0,002
  là 1 item ở n=500, và Wilson đồ chơi ở mọi n tới 5.000 đều chồng
  nhau rộng, nên thứ hạng retrieval vs shortlist+7B chưa tách được
  bằng thống kê từ abstract.
- **CVE mới: TF-IDF shortlist hơn rõ hơn:** +4,3 điểm so với 0,579
  (cắt 43/421 ≈ 10,21% lỗi) và +8,9 điểm so với 0,533 (cắt
  89/467 ≈ 19,06% lỗi); hai đối thủ cách nhau 4,6 điểm. Nhưng abstract
  không gắn tên phương pháp cho 0,579/0,533 trong câu đó, cũng không
  cho n, nên không biết chênh này có ý nghĩa hay là của phương pháp nào.
- **800 CVE development: độ phân giải 1 item = 0,125 điểm.** "Không
  đổi kết quả" của learned gate/prompt giàu hơn không kèm số, nên thay
  đổi dưới vài item — hoặc thay đổi thật bị làm tròn nuốt — đều tương
  thích với abstract.
- **Text thêm ép sang node mạnh chênh 5,5 lần giữa hai điều kiện**
  (4,4% vs 0,8%, chênh 3,6 điểm; 44 vs 8 request/1.000). Nếu node mạnh
  đắt hơn nhiều lần, đây là kênh chi phí ẩn của lưới, nhưng abstract
  không nói hai tỉ lệ thuộc nhiệm vụ/điều kiện nào hay chi phí node.
- **Guarded retraining: "hai phiên bản có hại" không mẫu số.** Ship
  2/2 hay 2/200 đều tương thích; "đa số guard rows" chỉ cho >50% nhiễm
  train. Tỉ lệ thất bại của guard không suy ra được từ abstract.
- **300 nhãn vs hàng nghìn nhãn là ranh giới duy nhất được khẳng định
  mà không số:** mô hình lớn "có giúp" ở 300 nhãn nhưng độ lớn, nhiệm
  vụ và chi phí không nêu, nên điểm hòa vốn theo số nhãn — câu hỏi
  trung tâm của tiêu đề — không định lượng được từ abstract.

## Chạy

```bash
python3 -m unittest discover tests
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the SLMesh abstract
(arXiv:2612.45058): pre-specified mesh reward gains (+0.0010, -0.0002, 0)
sum to 0.0008 with mean 1/3750; the large model repairs only 32-44% of
classifier errors, capping toy oracle gain at error-rate x repair-rate
(e.g. 3.2-4.4 points at 10% error) versus ~0 realised. Banking
shortlist-5 + 7B on every item buys 42 extra correct per 1,000
(0.746 -> 0.788, cutting 21/127 of error) while plain retrieval reaches
0.790; their 3-decimal rounding intervals are disjoint yet toy Wilson
intervals overlap at every n up to 5,000 and n is unreported. On new
CVEs the TF-IDF shortlist leads by 4.3 and 8.9 points (error cuts
43/421 and 89/467) with unnamed runners-up. Forced strong-node rates
differ 5.5x (4.4% vs 0.8%); two harmful retrained versions ship with no
denominator; the 300-label regime where large models help carries no
numbers. Abstract-only; no reimplementation.
