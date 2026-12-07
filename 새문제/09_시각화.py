# =====================================================================
#  09단원 새 문제 - 시각화: 그래프 그리고 숫자로 검산하기   (초급 2 · 중급 2 · 고급 1)
# =====================================================================
#  이 단원에서 쓰는 문법
#    hist(bins) - 한 열이 어디에 몰렸나 (구간별 개수를 돌려줍니다)
#    plot + title/xlabel/ylabel/grid - 선 그래프와 꾸미기
#    bar + ylim - 막대 그래프와 세로축 자르기 함정
#    scatter + axhline - 점 그래프와 기준선
#    figure(figsize) · subplot · tight_layout - 한 화면에 여러 그래프
#  푸는 법: 각 문제 밑 [풀이 자리]에 직접 코드를 쓰고, 다 풀었으면 맨 아래 [정답 모음]과 비교하세요.
#  그래프는 눈으로만 보지 말고, 화면에 출력되는 숫자로 검산합니다.
# =====================================================================

import io  # [주의] 아래 [주의] 설명 참고

import matplotlib  # [주의] 아래 [주의] 설명 참고

# [주의] matplotlib.use("Agg") -> 그래프 창을 띄우지 않고 메모리에서만 그리게 합니다. 이 단원에서 안 배운 설정이지만, 창이 뜨면 실행이 멈추므로 씁니다.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

# 한글 글꼴 (윈도우 기준). 글꼴이 없는 컴퓨터는 이 줄을 'AppleGothic' 등으로 바꾸세요.
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

# [주의] io.StringIO(text) -> 글자 덩어리를 파일처럼 읽게 해 줍니다. 이 단원에서 안 배운 문법이지만, 데이터를 파일 없이 문제 안에 넣으려고 씁니다.
text1 = """측정시각,배치,온도,OP값,상태
09:00,로트A,858.0,60,정상
09:10,로트A,859.0,62,정상
09:20,로트A,857.0,95,정상
09:30,로트A,858.5,58,정상
09:40,로트A,859.5,61,정상
09:50,로트A,858.0,64,정상
09:00,로트B,860.0,70,정상
09:10,로트B,861.0,72,정상
09:20,로트B,860.5,68,정상
09:30,로트B,859.5,71,정상
09:40,로트B,860.0,93,정상
09:50,로트B,861.0,69,정상
09:00,로트C,859.0,75,정상
09:10,로트C,859.5,77,정상
09:20,로트C,865.0,92,승온
09:30,로트C,860.0,74,정상
09:40,로트C,859.5,76,정상
09:50,로트C,860.0,78,정상
"""
df = pd.read_csv(io.StringIO(text1))
lot_a = df[df["배치"] == "로트A"]
lot_c = df[df["배치"] == "로트C"]

# 공정 로그: OP값에 빈 칸이 3개 있습니다 (고급 문제용)
text2 = """측정시각,OP값
09:00,60
09:10,
09:20,70
09:30,80
09:40,
09:50,90
10:00,60
10:10,70
10:20,
10:30,80
10:40,90
10:50,100
"""
proc = pd.read_csv(io.StringIO(text2))

# ─────────────────────────────────────────────
# 문제 ① [초급] 온도 히스토그램 개수 세기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   plt.hist(값, bins=칸수) -> 값의 분포를 bins개 구간으로 나눠 그리고, 구간별 개수(counts)를 돌려줍니다.
#   plt.close() -> 그린 그래프를 닫습니다.
#   int() -> 숫자를 정수로 바꿉니다.
#   sum() -> 합계를 구합니다.
# [문제]
#   df["온도"]로 bins=4 히스토그램을 그리고, 돌려받은 counts를 정수 리스트로 만들어
#   "구간별 개수: [...]" 로 출력하세요. 이어서 "합계: 숫자"도 출력하세요.
# [예상 결과]
#   구간별 개수: [4, 11, 2, 1]
#   합계: 18
# [해설]
#   원리) hist는 (개수, 경계, 막대) 세 가지를 돌려줍니다. 첫 번째가 구간별 개수입니다.
#   함정) 개수는 소수(18.0)로 나오므로 int로 바꿔 줍니다.
#   검산) 개수의 합계는 전체 줄 수 18과 같아야 합니다.
# [풀이 자리]

counts, bound, line = plt.hist(df["온도"], bins=4)
# hist = 히스토그램 (이미 그래프가 그려짐)
# 히스토그램 세로 막대 그래프가 모여 본포를 이룬모양의 그래프
# 만약 bins를 설정안하면 10개의 칸으로 나눠진다.
# counts = 온도 개수(막대 그래프 값)
# bound = 그래프의 경계(막대 그래프 선)
# line은 경계사이의 선(그래프 모양(그냥 네모))
plt.close()
count = []
for c in counts:
    count.append(int(c))
print("구간별 개수", count)
print("합계:", counts.sum())
print("=" * 60)
# df['온도'] 4칸 짜리 그래프를 그려라
# hist는 (개수, 경계, 막대) 세 가지를 돌려줍니다

# ─────────────────────────────────────────────
# 문제 ② [초급] 로트C 선 그래프와 최고점 찾기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   plt.figure(figsize=(가로, 세로)) -> 그래프 도화지 크기를 정합니다.
#   plt.plot(x, y, marker="o") -> x, y를 짝지어 점을 찍고 선으로 잇습니다.
#   plt.title(글자) / plt.xlabel(글자) / plt.ylabel(글자) -> 제목과 두 축 이름을 붙입니다.
#   plt.grid(True) -> 격자선을 그립니다.
#   plt.close() -> 그린 그래프를 닫습니다.
#   max() -> 가장 큰 값을 구합니다.
#   tolist() -> 표의 열을 파이썬 리스트로 바꿉니다.
# [문제]
#   lot_c의 측정시각(x)과 온도(y)로 선 그래프를 그리고 제목·x축 이름·y축 이름·격자를 붙이세요.
#   그 뒤 그래프에서 가장 높이 솟은 점을 숫자로 확인합니다.
#   "최고 온도: 값 / 시각: [...]" 형태로 출력하세요. (조건 필터로 시각을 꺼냅니다)
# [예상 결과]
#   최고 온도: 865.0 / 시각: ['09:20']
# [해설]
#   원리) 선 그래프는 시간 변화를 봅니다. 눈으로 본 봉우리를 max와 필터로 다시 확인합니다.
#   함정) figure는 plot보다 먼저 씁니다. 뒤에 쓰면 빈 도화지가 하나 더 생깁니다.
#   검산) 로트C 데이터의 가장 큰 값 865.0이 그래프의 봉우리와 같아야 합니다.
# [풀이 자리]

#   plt.figure(figsize=(가로, 세로)) -> 그래프 도화지 크기를 정합니다.
#   plt.plot(x, y, marker="o") -> x, y를 짝지어 점을 찍고 선으로 잇습니다.
#   plt.title(글자) / plt.xlabel(글자) / plt.ylabel(글자) -> 제목과 두 축 이름을 붙입니다.
#   plt.grid(True) -> 격자선을 그립니다.
#   plt.close() -> 그린 그래프를 닫습니다.
plt.figure(figsize=(8, 4))
# 8, 4인치의 그래프 설정(왠만하면 10, 4로 함)
plt.plot(lot_c["측정시각"], lot_c["온도"], marker="o")
# x 값은 loc_c의 측정시각 y값은 온도 각 값마다 o모양의 마커를 표시해라
plt.title("LOT C")
# 그래프 제목은 LOT C
plt.xlabel("측정시각")
# x축 이름은 측정시각
plt.ylabel("lot_c 온도")
# y축 이름은 lot_c 온도
plt.grid(True)
# 격자선을 그려라(그래프가 잘보이게)
plt.close()
# 그래프 닫기(원래는 plt.savefig(경로..., 파일 이름) / plt.show()로 그래프를 저장하고 보여줘야한다)
top = lot_c["온도"].max()
print(f"최고온도: {top} / 그때 시각 {lot_c[lot_c['온도'] == top]['측정시각'].tolist()}")
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ③ [중급] 막대 그래프와 잘린 세로축 함정
# ─────────────────────────────────────────────
# [쓰는 함수]
#   groupby(열) -> 같은 값끼리 묶습니다.
#   mean() -> 평균을 구합니다.
#   round(자릿수) -> 반올림합니다.
#   plt.bar(항목, 값) -> 항목별 값을 막대로 그립니다.
#   plt.ylim(아래, 위) -> 세로축을 그 범위만 보이게 자릅니다.
#   plt.title(글자) -> 제목을 붙입니다.
#   plt.close() -> 그린 그래프를 닫습니다.
#   index / values -> 표의 이름표(항목) / 값을 꺼냅니다.
#   max() / min() -> 가장 큰 값 / 가장 작은 값입니다.
# [문제]
#   배치별 평균 온도(temp_mean)를 구해 막대 그래프로 그리고, 세로축을 858~861로 자르세요.
#   그리고 두 숫자를 출력하세요.
#     "실제 비율(최대/최소): 값"  (round(3))
#     "잘린 축 비율: 값"          ((최대-858)/(최소-858), round(2))
#   두 숫자가 얼마나 다른지 눈으로 비교합니다.
# [예상 결과]
#   실제 비율(최대/최소): 1.003
#   잘린 축 비율: 7.5
# [해설]
#   원리) 세로축을 858부터 자르면 막대 길이는 "평균-858"이 됩니다.
#   함정) 실제로는 1.00배 남짓인 차이가 그림에서는 몇 배처럼 보입니다. 자르면 "858부터"라고 밝혀야 합니다.
#   검산) 두 비율을 출력해 그림의 착시를 숫자로 확인합니다.
# [풀이 자리]

#  plt.bar(항목, 값) -> 항목별 값을 막대로 그립니다.
#  plt.ylim(아래, 위) -> 세로축을 그 범위만 보이게 자릅니다.
#  index / values -> 표의 이름표(항목) / 값을 꺼냅니다.
#  "잘린 축 비율: 값"((최대-858)/(최소-858), round(2))

temp_mean = df.groupby("배치")["온도"].mean()
# df 배치 값에 따른 온도의 평균을 구함
plt.bar(temp_mean.index, temp_mean.values)
# temp.mean의 index(배치)들을 항목으로 해서 온도 평균들을 값으로 하는 막대 그래프
plt.ylim(858, 861)
# 값을 858~861로 제한
plt.title("평균 온도")
# 제목은 평균온도
plt.close()
big, small = temp_mean.max(), temp_mean.min()
print(f"비율 최대 / 최소{round(big / small, 3)}")
print("잘린 축 비율:", round((big - 858) / (small - 858), 2))
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ④ [중급] 산점도 + 기준선 + 튀는 점 세기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   plt.scatter(x, y) -> 한 줄마다 점 하나를 찍습니다.
#   plt.axhline(y=값, color=..., linestyle="--") -> 가로 기준선을 긋습니다.
#   plt.xlabel(글자) / plt.ylabel(글자) -> 두 축 이름을 붙입니다.
#   plt.close() -> 그린 그래프를 닫습니다.
#   mean() / std() -> 평균 / 표준편차를 구합니다.
#   corr() -> 두 열의 상관(-1~+1)을 구합니다.
#   round(자릿수) -> 반올림합니다.
#   tolist() -> 열의 값을 파이썬 리스트로 꺼냅니다.
# [문제]
#   온도(x)와 OP값(y)으로 산점도를 그리고 y=90에 빨간 점선 기준선을 긋습니다. 축 이름도 붙이세요.
#   그림을 숫자로 확인합니다. 아래 세 줄을 출력하세요.
#     "기준선 위 점: 개수"            (OP값 > 90인 줄 수)
#     "평균±2표준편차 밖 온도: [...]"  (온도 열의 평균 ± 2*std 밖인 줄의 온도 리스트)
#     "상관: 값"                      (온도와 OP값, round(3))
# [예상 결과]
#   기준선 위 점: 3
#   평균±2표준편차 밖 온도: [865.0]
#   상관: 0.317
# [해설]
#   원리) 산점도의 점은 줄 하나입니다. 기준선 위 점을 눈으로 센 값을 조건 필터로 확인합니다.
#   함정) 상관이 크다고 원인이라고 단정하면 안 됩니다. 숫자는 관계의 세기만 알려 줍니다.
#   검산) 그림에서 보이는 위쪽 점의 수와 출력 개수가 같아야 합니다.
# [풀이 자리]

#   plt.scatter(x, y) -> 한 줄마다 점 하나를 찍습니다.
#   plt.axhline(y=값, color=..., linestyle="--") -> 가로 기준선을 긋습니다.
#   plt.xlabel(글자) / plt.ylabel(글자) -> 두 축 이름을 붙입니다.
plt.scatter(df["온도"], df["OP값"])
# x값이 온도, y값이 op값인 산점도 함수 그림
plt.axhline(y=90, color="red", linestyle="--")
# y값이 90이고 빨간색 --선으로 이루어진 기준선도 그림
plt.xlabel("온도")
# x값 이름은 온도
plt.ylabel("OP")
# y값 이름은 OP
plt.close()
# (실제로는 plt.savefig, plt.show()한 후) 그래프 닫음
big = df["온도"].mean() + 2 * df["온도"].std()
small = df["온도"].mean() - 2 * df["온도"].std()
print("기준선 위 점:", len(df[df["OP값"] > 90]))
print(
    "평균+,-2 표준편차 밖 온도:",
    df[(df["온도"] >= big) | (df["온도"] <= small)]["온도"].tolist(),
)
print("상관:", round(df["온도"].corr(df["OP값"]), 3))
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ⑤ [고급] 빈 칸을 채우기 전후를 한 화면에 비교
# ─────────────────────────────────────────────
# [쓰는 함수]
#   dropna() -> 빈 칸이 있는 값을 버립니다.
#   fillna(값) -> 빈 칸을 그 값으로 채웁니다.
#   isna() / sum() -> 빈 칸 여부(True/False) / 합계를 구합니다.
#   mean() / std() -> 평균 / 표준편차를 구합니다.
#   round(자릿수) -> 반올림합니다.
#   plt.figure(figsize=(가로, 세로)) -> 도화지 크기를 정합니다.
#   plt.subplot(행, 열, 칸번호) -> 한 화면을 바둑판으로 나누고 그릴 칸을 고릅니다.
#   plt.hist(값, bins=칸수) -> 분포를 그리고 구간별 개수를 돌려줍니다.
#   plt.title(글자) -> 제목을 붙입니다.
#   plt.tight_layout() -> 칸끼리 겹치지 않게 간격을 맞춥니다.
#   plt.close() -> 그린 그래프를 닫습니다.
#   int() -> 정수로 바꿉니다.
# [문제]
#   proc의 OP값(빈 칸 3개)을 두 가지로 다룹니다. before = 빈 칸을 버린 것, after = 평균으로 채운 것.
#   1행 2열 화면에서 1번 칸에 before, 2번 칸에 after의 hist(bins=4)를 그리고 칸마다 제목을 붙이세요.
#   그리고 다음을 출력하세요.
#     "빈 칸: 개수"
#     "before 개수/평균/표준편차: ..."  (표준편차는 round(2))
#     "after 개수/평균/표준편차: ..."
#     "before 구간별 개수: [...] 합계 ..."
#     "after 구간별 개수: [...] 합계 ..."
#   (hist가 돌려주는 개수는 칸마다 변수로 받아 정수 리스트로 바꿉니다)
# [예상 결과]
#   빈 칸: 3
#   before 개수/평균/표준편차: 9 77.78 13.94
#   after 개수/평균/표준편차: 12 77.78 11.89
#   before 구간별 개수: [2, 2, 2, 3] 합계 9
#   after 구간별 개수: [2, 5, 2, 3] 합계 12
# [해설]
#   원리) subplot으로 칸을 나눠 같은 방식으로 두 번 그리고, hist가 돌려준 개수로 검산합니다.
#   함정) 평균으로 채우면 평균은 그대로인데 표준편차는 줄고, 평균 구간에 개수가 몰립니다.
#   검산) before 합계는 12-3=9, after 합계는 12여야 합니다.
# [풀이 자리]

#   plt.figure(figsize=(가로, 세로)) -> 도화지 크기를 정합니다.
#   plt.subplot(행, 열, 칸번호) -> 한 화면을 바둑판으로 나누고 그릴 칸을 고릅니다.
#   plt.hist(값, bins=칸수) -> 분포를 그리고 구간별 개수를 돌려줍니다.
#   plt.title(글자) -> 제목을 붙입니다.
#   plt.tight_layout() -> 칸끼리 겹치지 않게 간격을 맞춥니다.

before = proc["OP값"].dropna()
# before = OP값의 nan을 없앰 (전체 개수가 줄어듬)
after = proc["OP값"].fillna(proc["OP값"].mean())
# after = OP값의 nan을 OP값의 평균으로 채움
plt.figure(figsize=(8, 3))
# (8,3)인치의 그래프 그림
plt.subplot(1, 2, 1)
# 1행 2열로 이루어진 두 화면을 놔둠(그중 첫번째 화면에 그래프를 그리겠다!)
c1, _, _ = plt.hist(before, bins=4)
# NAN이 없는 OP값들의 히스토그램을 4칸으로 나눠 그림(bins 값 없으면 10칸)
# c1 = 히스토그램 막대 그래프 값 / _는 막대 그래프 경계값 / _는 막대 그래프 네모 (_는 쓸일없을때 사용함)
plt.title("버린 것들")
# 그래프 제목은 버린 것들
plt.subplot(1, 2, 2)
# 아까 그렸던 두 화면에 두번째 화면에 그래프를 그리겠다!
c2, _, _ = plt.hist(after, bins=4)
# nan값들을 평균으로 채운 OP값들의 히스토그램을 그림
# 2번 칸에 after의 hist(bins=4)
plt.title("평균으로 채운 것들")
# 평균 채운 히스토그램 이름은 평균으로 채운 것들
plt.tight_layout()
# tight_layout 간격을 맞추기
# plt.savefig(파일 경로, 저장할 이름) 그래프 저장 / plt.show() 그래프를 보여준다
plt.close()
print("빈 칸:", int(proc["OP값"].isna().sum()))
print(
    f"before 개수 {len(before)} / 평균 {round(before.mean(), 2)} / 표준편차 {round(before.std(), 2)}"
)
print(
    f"after 개수 {len(after)} / 평균 {round(after.mean(), 2)} / 표준편차 {round(after.std(), 2)}"
)
print("before 구간별 개수:", [int(c) for c in c1], "합계", int(c1.sum()))
print("after 구간별 개수:", [int(c) for c in c2], "합계", int(c2.sum()))
print("=" * 60)
# =====================================================================
#  정답 모음  (다 풀고 나서 보세요)
# =====================================================================
# ── 정답 ① ──
print("[정답 ①]")
counts, edges, _ = plt.hist(df["온도"], bins=4)
plt.close()
print("구간별 개수:", [int(c) for c in counts])
print("합계:", int(counts.sum()))

# ── 정답 ② ──
print("[정답 ②]")
plt.figure(figsize=(8, 4))
plt.plot(lot_c["측정시각"], lot_c["온도"], marker="o")
plt.title("로트C 온도 변화")
plt.xlabel("측정시각")
plt.ylabel("온도(℃)")
plt.grid(True)
plt.close()
top = lot_c["온도"].max()
print("최고 온도:", top, "/ 시각:", lot_c[lot_c["온도"] == top]["측정시각"].tolist())

# ── 정답 ③ ──
print("[정답 ③]")
temp_mean = df.groupby("배치")["온도"].mean()
plt.bar(temp_mean.index, temp_mean.values)
plt.ylim(858, 861)
plt.title("배치별 평균 온도")
plt.close()
hi, lo = temp_mean.max(), temp_mean.min()
print("실제 비율(최대/최소):", round(hi / lo, 3))
print("잘린 축 비율:", round((hi - 858) / (lo - 858), 2))

# ── 정답 ④ ──
print("[정답 ④]")
plt.scatter(df["온도"], df["OP값"])
plt.axhline(y=90, color="red", linestyle="--")
plt.xlabel("온도(℃)")
plt.ylabel("OP값")
plt.close()
high = df["온도"].mean() + 2 * df["온도"].std()
low = df["온도"].mean() - 2 * df["온도"].std()
print("기준선 위 점:", len(df[df["OP값"] > 90]))
print(
    "평균±2표준편차 밖 온도:",
    df[(df["온도"] >= high) | (df["온도"] <= low)]["온도"].tolist(),
)
print("상관:", round(df["온도"].corr(df["OP값"]), 3))

# ── 정답 ⑤ ──
print("[정답 ⑤]")
before = proc["OP값"].dropna()
after = proc["OP값"].fillna(proc["OP값"].mean())
plt.figure(figsize=(8, 3))
plt.subplot(1, 2, 1)
c1, _, _ = plt.hist(before, bins=4)
plt.title("버린 것(before)")
plt.subplot(1, 2, 2)
c2, _, _ = plt.hist(after, bins=4)
plt.title("평균으로 채운 것(after)")
plt.tight_layout()
plt.close()
print("빈 칸:", int(proc["OP값"].isna().sum()))
print(
    "before 개수/평균/표준편차:",
    len(before),
    round(before.mean(), 2),
    round(before.std(), 2),
)
print(
    "after 개수/평균/표준편차:",
    len(after),
    round(after.mean(), 2),
    round(after.std(), 2),
)
print("before 구간별 개수:", [int(c) for c in c1], "합계", int(c1.sum()))
print("after 구간별 개수:", [int(c) for c in c2], "합계", int(c2.sum()))
