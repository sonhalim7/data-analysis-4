# =====================================================================
#  10단원 새 문제 - 시각화 리포트: 그림은 숫자로 검산한다   (초급 2 · 중급 2 · 고급 1)
# =====================================================================
#  이 단원에서 쓰는 문법
#    1) hist(bins=) 와 ax.patches  - 칸 수를 정하고, 그려진 막대 개수를 센다
#    2) plt.subplots(행, 열) · suptitle · tight_layout  - 칸 여러 개를 한 장으로
#    3) bar 와 ax.text  - 막대 머리에 숫자 글자 달기, ax.texts 로 글자 읽기
#    4) boxplot  - 그룹별 흩어짐 비교 (평균 막대의 함정)
#    5) corr(numeric_only=True) · imshow(vmin, vmax) · colorbar  - 상관 히트맵
#  푸는 법: 각 문제 밑 [풀이 자리]에 직접 코드를 쓰고, 다 풀었으면 맨 아래 [정답 모음]과 비교하세요.
#  이 파일은 그림 창을 띄우지 않고, 그림 파일도 저장하지 않습니다.
#  그림은 그린 뒤 "화면에 찍히는 숫자"(막대 개수, 글자, 축 개수)로 맞게 그렸는지 검산합니다.
# =====================================================================

import io  # [주의] 아래 설명 참고

import matplotlib

# [주의] matplotlib.use("Agg") -> 화면 창을 띄우지 않고 메모리에서만 그리게 합니다. 이 단원에서 안 배운 설정이지만, 창이 뜨지 않고 끝까지 실행되게 하려고 씁니다.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager

for font_name in ("Malgun Gothic", "AppleGothic", "NanumGothic"):
    if font_name in {f.name for f in font_manager.fontManager.ttflist}:
        plt.rcParams["font.family"] = font_name
        break
plt.rcParams["axes.unicode_minus"] = False

# 열처리 공정 측정 기록 24줄 (라인 3개 x 8줄). 이상 3줄은 온도가 튀고 제어출력이 한계 근처입니다.
text = """라인,소입로온도,제어출력,세정기,CP값,판정
주간,860.2,47,64.6,0.50,정상
주간,861.0,44,65.2,0.49,정상
주간,859.5,52,64.9,0.51,정상
주간,862.1,36,65.4,0.47,정상
주간,853.0,96,65.0,0.41,이상
주간,860.8,45,64.8,0.50,정상
주간,861.6,40,65.3,0.48,정상
주간,867.2,8,64.8,0.58,이상
야간,860.5,46,60.5,0.50,정상
야간,859.9,51,69.0,0.51,정상
야간,861.3,42,63.0,0.49,정상
야간,860.0,50,67.5,0.50,정상
야간,862.0,35,61.5,0.47,정상
야간,859.2,55,68.5,0.52,정상
야간,861.8,38,64.0,0.48,정상
야간,860.4,48,66.0,0.50,정상
특근,860.7,45,63.0,0.50,정상
특근,859.7,53,67.0,0.51,정상
특근,861.1,43,64.0,0.49,정상
특근,854.1,91,66.0,0.42,이상
특근,860.3,49,62.5,0.50,정상
특근,862.4,33,67.5,0.46,정상
특근,859.4,54,65.5,0.52,정상
특근,860.9,44,64.5,0.50,정상
"""
# [주의] io.StringIO(text) -> 글자 덩어리를 파일처럼 읽게 해 줍니다. 이 단원에서 안 배운 문법이지만, 데이터를 파일 없이 문제 안에 넣으려고 씁니다.
df = pd.read_csv(io.StringIO(text))
lines = ["주간", "야간", "특근"]  # 라인 순서를 고정해 두는 목록
temp = df["소입로온도"]


# ─────────────────────────────────────────────
# 문제 ① [초급] bins 를 바꾸고 막대 개수로 검산하기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   plt.figure() -> 새 도화지를 한 장 만듭니다.
#   plt.hist(값, bins=) -> 값을 bins 개의 칸으로 나눠 히스토그램을 그립니다.
#   plt.gca() -> 지금 그리고 있는 칸(ax)을 꺼냅니다.
#   .patches -> 칸 위에 그려진 막대(네모)들의 목록입니다.
#   np.histogram(값, bins=) -> 그리지 않고 칸별 줄 수만 세어 (개수, 경계) 두 묶음으로 줍니다.
#   [0] -> 두 묶음 중 첫째, 칸별 개수를 고릅니다.
#   .sum() -> 묶음의 합을 구합니다.
#   int() -> 소수 없는 정수로 바꿉니다.
#   plt.close() -> 다 그린 도화지를 닫습니다.
# [문제]
#   소입로온도(temp)를 bins=4 와 bins=8 로 각각 히스토그램으로 그리세요.
#   그릴 때마다 한 줄씩 이렇게 출력하세요.
#   bins = 4 / 막대 수: ? / 줄 수 합: ?
#   (막대 수는 그려진 막대를 세고, 줄 수 합은 np.histogram 의 칸별 개수 합입니다)
# [예상 결과]
#   bins = 4 / 막대 수: 4 / 줄 수 합: 24
#   bins = 8 / 막대 수: 8 / 줄 수 합: 24
# [해설]
#   원리) bins 는 칸 수라서, 그려진 막대 수(patches 의 길이)가 bins 와 같습니다.
#   함정) np.histogram 은 값 두 묶음을 주므로 [0] 으로 개수 쪽을 골라야 합니다.
#   검산) 칸이 몇 개든 줄 수 합은 전체 줄 수(24)와 같아야 합니다.
# [풀이 자리]

#   plt.figure() -> 새 도화지를 한 장 만듭니다.
#   plt.hist(값, bins=) -> 값을 bins 개의 칸으로 나눠 히스토그램을 그립니다.
#   plt.gca() -> 지금 그리고 있는 칸(ax)을 꺼냅니다.
#   .patches -> 칸 위에 그려진 막대(네모)들의 목록입니다.
#   np.histogram(값, bins=) -> 그리지 않고 칸별 줄 수만 세어 (개수, 경계) 두 묶음으로 줍니다.
#   [0] -> 두 묶음 중 첫째, 칸별 개수를 고릅니다.
for b in (4, 8):
    plt.figure()
    # 그래프 그릴 도화지 준비
    plt.hist(temp, bins=b)
    # plt.hist(값, bins=) -> 값을 bins 개의 칸으로 나눠 히스토그램을 그립니다. temp칸을 4칸, 8칸으로 나눈다.
    print(
        "bins =",
        b,
        "/ 막대 수:",
        len(plt.gca().patches),
        "/ 줄 수 합:",
        int(np.histogram(temp, bins=b)[0].sum()),
    )
    # plt.gca = 지금 그리고 있는 칸을 표시한다. / pathces는 도형들 -> 도형(막대)개수 들고와라!
    # np.histogram -> 히스토그램 값만 표시(그래서 pd에는 있는 막대 그래프 변수가 없음)
    # np.histogram에는 각 그래프 값 / 그래프의 경계선만 존재함 -> np.histogram[0]은 각 데이터의 합
    # 따라서 np.histogram[0]은 각 데이터의 개수 -> sum하면 전체 데이터 개수가 나옴
    plt.close()
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ② [초급] subplots 한 장에 막대와 산점도 담기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   plt.subplots(행, 열, figsize=) -> 칸 여러 개를 한 번에 받아 fig(도화지)와 axes(칸 묶음)를 줍니다.
#   groupby("라인")["제어출력"].mean() -> 라인별 제어출력 평균을 구합니다.
#   reindex(lines) -> 주간·야간·특근 순서로 줄을 고정합니다.
#   ax.bar(이름, 높이) -> 막대그래프를 그립니다.
#   ax.text(x, y, 글자, ha=) -> 그림 안 정한 자리에 글자를 찍습니다.
#   format(숫자, ".1f") -> 숫자를 소수 첫째 자리 글자로 바꿉니다.
#   ax.scatter(x, y) -> 점 그래프를 그립니다.
#   fig.suptitle(글자) -> 그림 전체 제목을 답니다.
#   fig.tight_layout() -> 글자 겹침을 자동으로 정리합니다.
#   fig.axes -> 그림 안 칸 전체의 목록입니다.
#   ax.patches -> 칸 위의 막대 목록입니다.
#   ax.texts -> 칸 위에 찍은 글자 목록입니다.
#   .get_text() -> 글자 상자에서 글자를 꺼냅니다.
#   plt.close(fig) -> 그 도화지를 닫습니다.
#   values -> 열이나 표의 값을 줄 번호 없는 NumPy 배열로 꺼냅니다. 괄호 없이 씁니다.
# [문제]
#   subplots(1, 2) 로 칸 두 개를 만드세요. 왼쪽 칸에는 라인별 제어출력 평균 막대를 그리고
#   막대 머리마다 평균을 소수 첫째 자리 글자로 찍으세요(막대 높이 자리에 글자). 오른쪽 칸에는
#   소입로온도(x)와 제어출력(y) 산점도를 그리세요. suptitle 과 tight_layout 도 다세요.
#   다 그린 뒤 이렇게 두 줄을 출력하세요.
#   칸 수: ? / 막대 수: ?
#   막대 머리 글자: [...]
# [예상 결과]
#   칸 수: 2 / 막대 수: 3
#   막대 머리 글자: ['46.0', '45.6', '51.5']
# [해설]
#   원리) ax.text 로 찍은 글자는 ax.texts 에 쌓여서, 그림을 안 열어도 숫자를 읽을 수 있습니다.
#   함정) 칸이 둘이면 axes 도 둘이라 axes[0], axes[1] 로 칸을 골라 그려야 합니다.
#   검산) 칸 수 2, 막대 수 3(라인 수), 글자 3개가 모두 맞으면 그림이 의도대로 그려진 것입니다.
# [풀이 자리]

# plt.subplots(행, 열, figsize=) -> 칸 여러 개를 한 번에 받아 fig(도화지)와 axes(칸 묶음)를 줍니다
fig1, fig2 = plt.subplots(1, 2, figsize=(8, 3))
# fig1은 도화지 그 자체 fig2는 칸이 두개로 나눠진 그래프 그릴 곳
# figsize = 실무에서 8,3이나 8,4로 많이 잡는다고 함
# 8,3인치 도화지에 1행 2열 칸을 만든다 (두 칸으로 나눔)
m = df.groupby("라인")["제어출력"].mean().reindex(lines)
# 라인 값에 따른 제어출력값의 평균을 구한다 -> groupby는 값을 내림차순으로 정리하기 때문에 reindex로 index값을 다시 정한다.
# lines = ["주간", "야간", "특근"]
# reindex(lines) -> 주간·야간·특근 순서로 줄을 고정합니다.
fig2[0].bar(lines, m.values)
# 그래프 그리는 곳의 첫번째 칸은 바 그래프로 x값은 lines, y값은 m.values(라인에 따른 제어출력 평균)이다.
for i in range(3):
    fig2[0].text(i, m.values[i], format(m.values[i], ".1f"), ha="center")
    # 첫번째 그래프의 각 막대에 값을 소숫점 한자리로 가운데에 넣어라
fig2[1].scatter(df["소입로온도"], df["제어출력"])
# 그래프2은 선점도 그래프 x는 소입로온도 / y는 제어출력
fig1.suptitle("제어출력 리포트")
# 도화지 전체 이름은 제어출력 리포트(그래프 1,2 둘다 포함)
fig1.tight_layout()
# fig.tight_layout() -> 글자 겹침을 자동으로 정리합니다.
print("칸 수:", len(fig1.axes), "/ 막대 수:", len(fig2[0].patches))
# axes는 그림 칸 안 전체의 목록 / patches는 그림 목록 (막대그래프에서의 막대)
print("막대 머리 글자:", [t.get_text() for t in fig2[0].texts])
# 막대의 모든 글자를 뽑아와라
plt.close(fig1)
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ③ [중급] 평균은 같은데 흩어짐은 다르다 - 박스플롯
# ─────────────────────────────────────────────
# [쓰는 함수]
#   groupby("라인")["세정기"].mean() -> 라인별 세정기 평균을 구합니다.
#   groupby("라인")["세정기"].std() -> 라인별 세정기 표준편차(흩어진 정도)를 구합니다.
#   reindex(lines) -> 주간·야간·특근 순서로 줄을 고정합니다.
#   round(소수 자리) -> 소수 몇째 자리까지 남길지 정합니다.
#   to_dict() -> 결과를 {이름: 값} 딕셔너리로 바꿉니다.
#   .values -> 열의 숫자만 NumPy 묶음으로 꺼냅니다.
#   plt.subplots() -> 칸 하나짜리 도화지를 받아 fig 와 ax 를 줍니다.
#   ax.boxplot([...], patch_artist=True) -> 그룹별 값 목록들로 박스플롯을 그리고 네모를 색으로 채웁니다.
#   ax.set_xticks([1, 2, 3], lines) -> 칸 이름(눈금 글자)을 달아 줍니다.
#   np.percentile(값, 75) -> 값의 75% 지점 숫자를 구합니다.
#   ax.patches -> 칸 위의 네모 목록입니다(박스플롯은 상자마다 네모 하나).
#   float() -> NumPy 숫자를 일반 소수로 바꿉니다.
#   plt.close() -> 그림을 닫아서 메모리에서 비웁니다.
# [문제]
#   라인별 세정기의 평균과 표준편차를 소수 둘째 자리까지 출력하세요.
#   이어서 라인별 세정기 값 목록을 만들어 박스플롯을 그리고(patch_artist=True, 칸 이름 달기)
#   그려진 상자 개수를 출력하세요. 마지막으로 라인마다 상자 높이(75% 지점 - 25% 지점)를
#   소수 둘째 자리까지 한 줄씩 출력하세요.
#   출력 형식은 아래 [예상 결과]와 같습니다.
# [예상 결과]
#   평균: {'주간': 65.0, '야간': 65.0, '특근': 65.0}
#   표준편차: {'주간': 0.28, '야간': 3.23, '특근': 1.81}
#   상자 개수: 3
#   주간 상자 높이: 0.42
#   야간 상자 높이: 5.12
#   특근 상자 높이: 2.5
# [해설]
#   원리) 평균 막대는 흩어짐을 버립니다. 박스플롯의 상자 높이(75%-25%)가 흩어짐을 보여 줍니다.
#   함정) 평균이 셋 다 65.0 이라 막대로 그리면 라인이 똑같아 보입니다. 표준편차와 상자 높이로 확인합니다.
#   검산) 상자 개수는 라인 수와 같은 3이고, 상자 높이는 표준편차와 같은 순서로 커집니다.
# [풀이 자리]

print("[정답 ③]")
group = df.groupby("라인")["세정기"]
# to_dict() -> 결과를 {이름: 값} 딕셔너리로 바꿉니다.
print("평균:", group.mean().reindex(lines).round(2).to_dict())
# groupby했을때 평균을 내림차순하지말고 lines 변수 순서대로 배치해라
print("표준편차:", group.std().reindex(lines).round(2).to_dict())
# groupby했을때 표준편차를 내림차순하지말고 lines 변수 순서대로 배치해라
groups = [df[df["라인"] == n]["세정기"].values for n in lines]
# 라인이 n인 df의 세정기 값들
fig, ax = plt.subplots()
# plt.subplots() -> 칸 하나짜리 도화지를 받아 fig 와 ax 를 줍니다.
# fig = 전체 / ax는 그래프 그릴 곳
ax.boxplot(groups, patch_artist=True)
# 그래프를 그룹별 박스플롯으로 그려라(25% 75% iqr값들이 표시된 그래프)
# patch_artist=True 각 격자에 색을 넣어라
ax.set_xticks([1, 2, 3], lines)
# ax.set_xticks([1, 2, 3], lines) -> 칸 이름(눈금 글자)을 달아 줍니다. (1, 2, 3대신 lines 리스트 안에 값으로)
print("상자 개수:", len(ax.patches))
# 그래프 모든 격자를 꺼내와라 ax.pathces
for i in range(3):
    print(
        lines[i],
        "상자 높이:",
        round(float(np.percentile(groups[i], 75) - np.percentile(groups[i], 25)), 2),
    )
plt.close(fig)
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ④ [중급] 상관 히트맵 - 빠진 열과 색의 자
# ─────────────────────────────────────────────
# [쓰는 함수]
#   df.corr(numeric_only=True) -> 숫자 열끼리의 상관계수 행렬을 구합니다. 글자 열은 말없이 빠집니다.
#   list(cm.columns) -> 행렬 열 이름을 목록으로 꺼냅니다.
#   plt.subplots() -> 칸 하나짜리 도화지를 받아 fig 와 ax 를 줍니다.
#   ax.imshow(표, cmap=, vmin=, vmax=) -> 숫자 표를 색 격자로 그리고, 색의 양 끝 숫자를 못 박습니다.
#   fig.colorbar(im, ax=ax) -> 그림 옆에 색 막대를 달아 줍니다.
#   cm.iloc[i, j] -> 행렬의 i번째 줄 j번째 칸 숫자를 꺼냅니다.
#   format(숫자, ".2f") -> 숫자를 소수 둘째 자리 글자로 바꿉니다.
#   ax.text(x, y, 글자, ha=) -> 칸 안에 글자를 찍습니다.
#   ax.texts -> 칸 위에 찍은 글자 목록입니다.
#   .get_text() -> 글자 상자에서 글자를 꺼냅니다.
#   fig.axes -> 그림 안 칸 전체의 목록입니다.
#   round(소수 자리), float() -> 소수 자리를 정하고 일반 소수로 바꿉니다.
#   plt.close() -> 그림을 닫아서 메모리에서 비웁니다.
#   values -> 열이나 표의 값을 줄 번호 없는 NumPy 배열로 꺼냅니다. 괄호 없이 씁니다.
# [문제]
#   df.corr(numeric_only=True) 로 행렬 cm 을 만들고, 들어간 열 목록과 빠진 열 목록을 출력하세요.
#   cm 을 imshow(cmap="coolwarm", vmin=-1, vmax=1)로 히트맵으로 그리고 컬러바를 단 뒤,
#   각 칸에 상관계수를 소수 둘째 자리 글자로 찍으세요. 그다음 아래 세 줄을 출력하세요.
#   칸 글자 수 / 맨 왼쪽 위 글자 / 소입로온도-제어출력 상관계수(소수 셋째 자리)
#   마지막으로 그림 안 칸 수(fig.axes)도 출력하세요.
# [예상 결과]
#   들어간 열: ['소입로온도', '제어출력', '세정기', 'CP값']
#   빠진 열: ['라인', '판정']
#   칸 글자 수: 16 / 맨 왼쪽 위 글자: 1.00
#   소입로온도-제어출력: -0.997
#   그림 안 칸 수: 2
# [해설]
#   원리) numeric_only=True 는 숫자 열만 재고, vmin=-1, vmax=1 은 색의 자를 상관계수의 원래 범위로 고정합니다.
#   함정) 글자 열(라인·판정)은 에러 없이 조용히 빠집니다. 빠진 열을 직접 찍어 봐야 합니다.
#   검산) 4x4 칸이니 글자 16개, 대각선은 자기 자신이라 1.00 입니다. 컬러바도 칸이라 fig.axes 는 2 입니다.
# [풀이 자리]

# df.corr(numeric_only=True) -> 숫자 열끼리의 상관계수 행렬을 구합니다. 글자 열은 말없이 빠집니다.
cm = df.corr(numeric_only=True)
print("들어간 열:", list(cm.columns))
# 숫자로만 이루어진 열
print("빠진 열:", [c for c in df.columns if c not in cm.columns])
# 숫자로만 이루어지지 않은 열
fig, ax = plt.subplots()
im = ax.imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
# ax.imshow(표, cmap=색, vmin= 젤 cool한색, vmax= 젤 warm한 색) -> 숫자 표를 색 격자로 그리고,
# 색의 양 끝 숫자를 못 박습니다.
# imshow 각 격자가 중앙(0)에서 커질 수록 빨강 / 작아질 수록 파랑으로 표시되는 색 격자 그래프
fig.colorbar(im, ax=ax)
# fig.colorbar(im, ax=ax) -> 그림 옆에 색 막대를 달아 줍니다.
for i in range(4):
    for j in range(4):
        ax.text(j, i, format(cm.iloc[i, j], ".2f"), ha="center")
        # 각 격자 중앙에 값들을 넣어라
# cm.iloc[i, j] -> 행렬의 i번째 줄 j번째 칸 숫자를 꺼냅니다.
print("칸 글자 수:", len(ax.texts), "/ 왼쪽 위 글자:", ax.texts[0].get_text())
print("소입로온도-제어출력:", round(float(cm.iloc[0, 1]), 3))
print("그림 칸 수:", len(fig.axes))
plt.close(fig)
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ⑤ [고급] 2x2 리포트 한 장 - 그리고 숫자로 검산
# ─────────────────────────────────────────────
# [쓰는 함수]
#   plt.subplots(2, 2, figsize=) -> 칸 네 개를 받아 axes[행][열] 로 고릅니다.
#   groupby(["라인", "판정"]).size() -> 라인과 판정 조합별 줄 수를 셉니다.
#   unstack() -> 세로로 긴 결과를 가로 표(교차표)로 펼칩니다. 없는 조합은 빈 칸(NaN)이 됩니다.
#   fillna(0) -> 빈 칸을 0 으로 채웁니다.
#   sum(axis=1) -> 줄마다(가로로) 합을 구합니다.
#   ax.hist(값, bins=) -> 칸 위에 히스토그램을 그립니다.
#   ax.axvline(x=, color=, linestyle=) -> 세로 기준선을 긋습니다.
#   ax.bar(이름, 높이) -> 막대를 그립니다.
#   ax.text(x, y, 글자, ha=) -> 막대 머리에 글자를 찍습니다.
#   format(숫자, ".1f") -> 소수 첫째 자리 글자로 바꿉니다.
#   ax.boxplot([...], patch_artist=True) -> 라인별 박스플롯을 그립니다.
#   ax.set_xticks([1, 2, 3], lines) -> 박스플롯 칸 이름을 답니다.
#   corr(numeric_only=True) -> 숫자 열끼리 상관계수 행렬을 구합니다.
#   ax.imshow(표, cmap=, vmin=, vmax=) -> 히트맵을 그립니다.
#   fig.colorbar(im, ax=칸) -> 그 칸 히트맵에 색 막대를 답니다.
#   ax.set_title(글자) -> 칸 제목을 답니다(칸에는 title 이 아니라 set_title).
#   fig.suptitle(글자), fig.tight_layout() -> 전체 제목과 간격 정리입니다. 그리기가 끝난 뒤 한 번 부릅니다.
#   fig.axes, ax.patches, ax.lines, ax.texts, .get_text() -> 그림 속 칸·막대·선·글자 목록을 읽습니다.
#   int(), round(), float(), len() -> 숫자를 다듬고 개수를 셉니다.
#   plt.close(fig) -> 도화지를 닫습니다.
#   reindex() -> 정한 순서대로 줄을 다시 늘어놓습니다.
#   values -> 열이나 표의 값을 줄 번호 없는 NumPy 배열로 꺼냅니다. 괄호 없이 씁니다.
# [문제]
#   subplots(2, 2) 로 리포트 한 장을 만드세요.
#     왼쪽 위  소입로온도 히스토그램(bins=6) + 855 와 866 에 세로 기준선
#     오른쪽 위 라인별 이상 비율(%) 막대 + 막대 머리에 소수 첫째 자리 글자
#              (이상이 한 줄도 없는 라인은 교차표에서 빈 칸이 되니 0 으로 채우세요)
#     왼쪽 아래 라인별 제어출력 박스플롯
#     오른쪽 아래 상관계수 히트맵(vmin=-1, vmax=1) + 컬러바
#   칸마다 set_title, 마지막에 suptitle 과 tight_layout 을 다세요. 그린 뒤 아래 줄을 출력하세요.
#   칸 수(컬러바 포함) / 기준선 개수 / 막대 머리 글자 목록 / 상자 개수 /
#   이상 줄 수 / 기준선 바깥 줄 수 / 두 수가 같은지(True 또는 False)
# [예상 결과]
#   칸 수: 5 / 기준선: 2 / 글자: ['25.0', '0.0', '12.5'] / 상자: 3
#   이상 줄 수: 3 / 기준선 바깥 줄 수: 3 / 같은가: True
# [해설]
#   원리) 그림마다 만든 것(막대·선·글자)이 ax 에 쌓이니, 화면에 찍은 숫자로 그림을 검산할 수 있습니다.
#   함정) 야간 라인은 이상이 0줄이라 교차표에서 NaN 이 됩니다. fillna(0) 을 빼면 막대와 글자가 깨집니다.
#   검산) 이상 3줄은 전부 기준선(855~866) 바깥이라 두 숫자가 같습니다. 칸은 4+컬러바 1 = 5 입니다.
# [풀이 자리]

cross = df.groupby(["라인", "판정"]).size().unstack()
# unstack() -> 세로로 긴 결과를 가로 표(교차표)로 펼칩니다. 없는 조합은 빈 칸(NaN)이 됩니다.
bad = cross["이상"].fillna(0)
# nan값을 0으로 채움
ratio = (bad / cross.sum(axis=1) * 100).reindex(lines)
# 내림차순 말고 lines 리스트 값들 순으로 비율을 새워라(unstack으로 인해 1행으로 이루어져있어 axis = 1)
fig, axes = plt.subplots(2, 2, figsize=(9, 7))
# fig = 9, 7인치 도화지
# axes = 2행 2열 4칸의 그래프 그리는 곳
axes[0][0].hist(temp, bins=6)
# 첫번째 칸에 6칸의 온도 히스토그램을 그린다.
axes[0][0].axvline(x=855, color="red", linestyle="--")
axes[0][0].axvline(x=866, color="red", linestyle="--")
# ax.axvline(x= 값, color=색, linestyle= 선모양) -> 세로 기준선을 긋습니다.
axes[0][0].set_title("소입로온도 분포")
axes[0][1].bar(lines, ratio.values)
# 두번째 그래프는 x축 lines, y축 비율 값들의 막대 그래프
for i in range(3):
    axes[0][1].text(i, ratio.values[i], format(ratio.values[i], ".1f"), ha="center")
    # 각 막대 중앙에 비율값들을 넣어라
axes[0][1].set_title("라인별 이상 비율(%)")
axes[1][0].boxplot(
    [df[df["라인"] == n]["제어출력"].values for n in lines], patch_artist=True
)
# 세번째 그래프는 박스플룻(중앙값, 25% iqr등 표시하는 그래프)
# 각 라인에 따른 제어출력값들 -> 그래프에 색을 넣어라
axes[1][0].set_xticks([1, 2, 3], lines)
# ax.set_xticks([1, 2, 3], lines) -> 박스플롯 칸 이름을 답니다.
# 1, 2, 3대신 lines에 있는 값들로
axes[1][0].set_title("라인별 제어출력")
cm = df.corr(numeric_only=True)
# 숫자만 존재하는 상관계수 값들
im = axes[1][1].imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
# 네번째 그래픞 ax.imshow(표, cmap=색, vmin=, vmax=) -> 히트맵을 그립니다.
fig.colorbar(im, ax=axes[1][1])
# 그래프 옆에 색깔표시 안내 바를 넣어라
axes[1][1].set_title("상관계수")
fig.suptitle("열처리 리포트")
# 전체 그래프를 표시하는 이름은 열처리 리프트
fig.tight_layout()
# 간격 알아서 정리해라
n_bad = len(df[df["판정"] == "이상"])
n_out = len(df[temp < 855]) + len(df[temp > 866])
print(
    "칸 수:",
    len(fig.axes),
    "/ 기준선:",
    len(axes[0][0].lines),
    "/ 글자:",
    [t.get_text() for t in axes[0][1].texts],
    "/ 상자:",
    len(axes[1][0].patches),
)
print("이상 줄 수:", n_bad, "/ 기준선 바깥 줄 수:", n_out, "/ 같은가:", n_bad == n_out)
plt.close(fig)
print("=" * 60)

# =====================================================================
#  정답 모음  (다 풀고 나서 보세요)
# =====================================================================
# ── 정답 ① ──
print("[정답 ①]")
for b in (4, 8):
    plt.figure()
    plt.hist(temp, bins=b)
    print(
        "bins =",
        b,
        "/ 막대 수:",
        len(plt.gca().patches),
        "/ 줄 수 합:",
        int(np.histogram(temp, bins=b)[0].sum()),
    )
    plt.close()

# ── 정답 ② ──
print("[정답 ②]")
fig, axes = plt.subplots(1, 2, figsize=(8, 3))
m = df.groupby("라인")["제어출력"].mean().reindex(lines)
axes[0].bar(lines, m.values)
for i in range(3):
    axes[0].text(i, m.values[i], format(m.values[i], ".1f"), ha="center")
axes[1].scatter(df["소입로온도"], df["제어출력"])
fig.suptitle("제어출력 리포트")
fig.tight_layout()
print("칸 수:", len(fig.axes), "/ 막대 수:", len(axes[0].patches))
print("막대 머리 글자:", [t.get_text() for t in axes[0].texts])
plt.close(fig)

# ── 정답 ③ ──
print("[정답 ③]")
g = df.groupby("라인")["세정기"]
print("평균:", g.mean().reindex(lines).round(2).to_dict())
print("표준편차:", g.std().reindex(lines).round(2).to_dict())
groups = [df[df["라인"] == n]["세정기"].values for n in lines]
fig, ax = plt.subplots()
ax.boxplot(groups, patch_artist=True)
ax.set_xticks([1, 2, 3], lines)
print("상자 개수:", len(ax.patches))
for i in range(3):
    print(
        lines[i],
        "상자 높이:",
        round(float(np.percentile(groups[i], 75) - np.percentile(groups[i], 25)), 2),
    )
plt.close(fig)

# ── 정답 ④ ──
print("[정답 ④]")
cm = df.corr(numeric_only=True)
print("들어간 열:", list(cm.columns))
print("빠진 열:", [c for c in df.columns if c not in cm.columns])
fig, ax = plt.subplots()
im = ax.imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
fig.colorbar(im, ax=ax)
for i in range(4):
    for j in range(4):
        ax.text(j, i, format(cm.iloc[i, j], ".2f"), ha="center")
print("칸 글자 수:", len(ax.texts), "/ 맨 왼쪽 위 글자:", ax.texts[0].get_text())
print("소입로온도-제어출력:", round(float(cm.iloc[0, 1]), 3))
print("그림 안 칸 수:", len(fig.axes))
plt.close(fig)

# ── 정답 ⑤ ──
print("[정답 ⑤]")
cross = df.groupby(["라인", "판정"]).size().unstack()
bad = cross["이상"].fillna(0)
ratio = (bad / cross.sum(axis=1) * 100).reindex(lines)
fig, axes = plt.subplots(2, 2, figsize=(9, 7))
axes[0][0].hist(temp, bins=6)
axes[0][0].axvline(x=855, color="red", linestyle="--")
axes[0][0].axvline(x=866, color="red", linestyle="--")
axes[0][0].set_title("소입로온도 분포")
axes[0][1].bar(lines, ratio.values)
for i in range(3):
    axes[0][1].text(i, ratio.values[i], format(ratio.values[i], ".1f"), ha="center")
axes[0][1].set_title("라인별 이상 비율(%)")
axes[1][0].boxplot(
    [df[df["라인"] == n]["제어출력"].values for n in lines], patch_artist=True
)
axes[1][0].set_xticks([1, 2, 3], lines)
axes[1][0].set_title("라인별 제어출력")
cm = df.corr(numeric_only=True)
im = axes[1][1].imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
fig.colorbar(im, ax=axes[1][1])
axes[1][1].set_title("상관계수")
fig.suptitle("열처리 리포트")
fig.tight_layout()
n_bad = len(df[df["판정"] == "이상"])
n_out = len(df[temp < 855]) + len(df[temp > 866])
print(
    "칸 수:",
    len(fig.axes),
    "/ 기준선:",
    len(axes[0][0].lines),
    "/ 글자:",
    [t.get_text() for t in axes[0][1].texts],
    "/ 상자:",
    len(axes[1][0].patches),
)
print("이상 줄 수:", n_bad, "/ 기준선 바깥 줄 수:", n_out, "/ 같은가:", n_bad == n_out)
plt.close(fig)
