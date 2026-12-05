# =====================================================================
#  11단원 새 문제 - 종합실습: 열기부터 한계 적기까지   (초급 2 · 중급 2 · 고급 1)
# =====================================================================
#  이 단원에서 쓰는 문법:
#   - 열어 보기·중복 제거: shape, duplicated, drop_duplicates
#   - 결측 처리: isna, fillna(median)
#   - 이상치 표시: quantile 로 IQR 기준 만들기, 함수 정의 def
#   - 채점: & ~ 로 맞춤·놓침·헛맞춤 세기, crosstab(혼동표)
#   - 기준선 비교: default_rng(0) 씨앗 고정 + permutation 으로 섞기 + for range(200)
#  푸는 법: 각 문제 밑 [풀이 자리]에 직접 코드를 쓰고, 다 풀었으면 맨 아래 [정답 모음]과 비교하세요.
# =====================================================================

import io

import numpy as np
import pandas as pd

# [주의] io.StringIO(text) -> 글자 덩어리를 파일처럼 읽게 해 줍니다. 이 단원에서 안 배운 문법이지만, 데이터를 파일 없이 문제 안에 넣으려고 씁니다.
text = """로트,온도,압력,불량
L01,200,50,0
L02,202,51,0
L03,198,50,0
L04,,52,0
L05,201,49,0
L06,260,50,1
L07,199,,0
L08,203,51,0
L08,203,51,0
L09,255,53,1
L10,200,50,0
L11,202,52,0
L12,197,50,0
L13,204,49,0
L14,258,51,1
L15,201,51,0
L16,199,50,0
"""
raw = pd.read_csv(io.StringIO(text))
# 불량: 1 = 불량, 0 = 정상. 온도·압력에 빈 칸이 있고, L08 줄이 두 번 들어 있습니다

# ─────────────────────────────────────────────
# 문제 ① [초급] 표 열어 보고 겹친 줄 지우기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   shape -> (줄 수, 열 수)를 알려 줍니다.
#   duplicated() -> 위에 이미 나온 줄이면 True 로 표시합니다.
#   sum() -> True 의 개수를 셉니다.
#   drop_duplicates() -> 겹친 줄을 지운 새 표를 돌려줍니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
# [문제]
#   raw 의 shape 를 한 줄로 출력하고, 겹친 줄이 몇 줄인지 센 뒤,
#   겹친 줄을 지운 표 clean 의 줄 수를 출력하세요.
#   출력: shape (줄, 열) / 겹친 줄 N 줄 / 지운 뒤 줄 수 M
# [예상 결과]
#   shape (17, 4)
#   겹친 줄 1 줄
#   지운 뒤 줄 수 16
# [해설]
#   원리) duplicated() 는 '두 번째부터' 겹친 줄만 True 로 표시해서, 합계가 곧 지워질 줄 수입니다.
#   함정) 표를 열자마자 평균부터 내면 L08 이 두 번 들어가 값이 틀어집니다. 열기 -> 중복 제거가 먼저입니다.
#   검산) 지운 뒤 줄 수 = 처음 줄 수 - 겹친 줄 수.
# [풀이 자리]
raw = pd.read_csv(io.StringIO(text))

print("raw shape", raw.shape)
dup = int(raw.duplicated().sum())
# duplicated() -> 위에 이미 나온 줄이면 True 로 표시합니다.
print("겹친 줄", dup)
drop = raw.drop_duplicates()
# 겹친 줄을 없앤 새로운 표를 만든다.
print("drop 후 줄 수", len(drop))
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ② [초급] 빈 칸 세고 중앙값으로 채우기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   drop_duplicates() -> 겹친 줄을 지운 새 표를 돌려줍니다.
#   isna() -> 빈 칸이면 True 로 표시합니다.
#   sum() -> 열마다 True 의 개수를 셉니다.
#   median() -> 가운데 값을 구합니다.
#   fillna() -> 빈 칸을 주어진 값으로 채웁니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
# [문제]
#   raw 에서 겹친 줄을 지운 표를 만들고, 온도 열의 빈 칸 수를 출력하세요.
#   그다음 온도 빈 칸을 온도의 중앙값으로 채운 열 temp 를 만들어
#   "중앙값 X / 채운 뒤 빈 칸 Y" 형식으로 출력하세요.
# [예상 결과]
#   온도 빈 칸 1
#   중앙값 201.0 / 채운 뒤 빈 칸 0
# [해설]
#   원리) 이상치(튀는 값)가 있는 열은 평균보다 중앙값이 덜 흔들려서 채움값으로 안전합니다.
#   함정) 중앙값은 '채우기 전' 열에서 구해야 합니다. median() 은 빈 칸을 건너뛰고 계산합니다.
#   검산) 채운 뒤 isna().sum() 이 0 이어야 합니다.
# [풀이 자리]

drop = raw.drop_duplicates()
print(f"온도 열의 빈칸 수 {drop['온도'].isna().sum()}")
temp = drop.fillna(drop["온도"].median())
mid = temp["온도"].median()
print(f"중앙값 {mid} / 채운 뒤 빈칸 {temp['온도'].isna().sum()}")
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ③ [중급] 이상치 표시 함수 만들고 혼동표 보기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   def -> 이름을 붙여 재사용할 수 있는 함수를 만듭니다.
#   drop_duplicates() -> 겹친 줄을 지운 새 표를 돌려줍니다.
#   fillna() -> 빈 칸을 주어진 값으로 채웁니다.
#   median() -> 가운데 값을 구합니다.
#   quantile() -> 작은 쪽에서 몇 % 지점의 값을 구합니다.
#   crosstab() -> 두 열을 가로·세로로 교차해 개수를 세는 표(혼동표)를 만듭니다.
#   to_string() -> 표를 줄임 없이 글자로 바꿔 보여 줍니다.
# [문제]
#   (1) 값 묶음 values 와 배수 k=1.5 를 받아, 사분위 범위(IQR) 밖이면 True 인 열을 돌려주는
#       함수 iqr_flags(values, k=1.5) 를 만드세요. (아래 Q1 - k*IQR 보다 작거나 Q3 + k*IQR 보다 크면 True)
#   (2) 겹친 줄을 지우고 온도 빈 칸을 중앙값으로 채운 표에 이 함수를 쓰고,
#       crosstab 으로 '이상치 표시' 줄과 '불량' 열을 교차한 표를 출력하세요.
# [예상 결과]
#   불량      0  1
#   온도
#   False  13  0
#   True    0  3
# [해설]
#   원리) 함수로 묶어 두면 온도뿐 아니라 압력에도 같은 기준을 한 줄로 씁니다.
#   함정) 표시가 True 인 줄이 곧 불량이라는 보장은 없습니다. 표로 겹침을 직접 세어 봐야 합니다.
#   검산) 표의 모든 칸을 더하면 지운 뒤 줄 수(16)와 같습니다.
# [풀이 자리]


def iqr_flags(values, k=1.5):
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    return (values < q1 - k * iqr) | (values > q3 + k * iqr)


# 범위를 벗어나면 True를 생성하는 함수

drop = raw.drop_duplicates()
temp = drop["온도"].fillna(drop["온도"].median())
temp_def = iqr_flags(temp)

print(pd.crosstab(temp_def, drop["불량"]).to_string())
# temp_def에서 True False를 뽑아주기 때문에 이를 x 축으로 쓴다.
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ④ [중급] 채점 함수와 '다 정상이라 찍기' 비교
# ─────────────────────────────────────────────
# [쓰는 함수]
#   def -> 이름을 붙여 재사용할 수 있는 함수를 만듭니다.
#   drop_duplicates() -> 겹친 줄을 지운 새 표를 돌려줍니다.
#   fillna() -> 빈 칸을 주어진 값으로 채웁니다.
#   median() -> 가운데 값을 구합니다.
#   quantile() -> 작은 쪽에서 몇 % 지점의 값을 구합니다.
#   mean() -> 평균을 구합니다. 참거짓에 쓰면 True 의 비율이 됩니다.
#   round() -> 소수 자리를 정해 반올림합니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
#   sum() -> 값을 모두 더합니다. 참/거짓에 쓰면 True 의 개수가 됩니다. axis 로 방향을 정할 수 있습니다.
# [문제]
#   (1) 표시(picked)와 정답(truth)이 참거짓 열로 들어오면
#       {"맞춤": .., "놓침": .., "헛맞춤": ..} 사전을 돌려주는 함수 grade(picked, truth) 를 만드세요.
#       맞춤 = 둘 다 True / 놓침 = 정답만 True / 헛맞춤 = 표시만 True
#   (2) 문제 ③ 과 같은 방법(중복 제거, 중앙값 채움, 온도 IQR 표시)으로 만든 표시를 채점해 사전을 출력하세요.
#   (3) '전부 정상이라고 찍기'의 정확도를 round(.., 3) 으로 출력하세요. (정확도 = 정상 줄의 비율)
#   iqr_flags 함수는 ③ 과 똑같이 다시 만들어 쓰세요.
# [예상 결과]
#   {'맞춤': 3, '놓침': 0, '헛맞춤': 0}
#   전부 정상 정확도 0.812
# [해설]
#   원리) & 는 '둘 다 참', ~ 는 뒤집기입니다. 맞춤·놓침·헛맞춤은 이 두 기호로 셉니다.
#   함정) 불량이 드물면 아무것도 안 해도 정확도가 높게 나옵니다. 그래서 정확도만 보면 속습니다.
#   검산) 맞춤 + 놓침 = 불량 줄 수, 맞춤 + 헛맞춤 = 표시한 줄 수.
# [풀이 자리]


def grade(picked, truth):
    return {
        "맞춤": int((picked & truth).sum()),
        "놓침": int((~picked & truth).sum()),
        "헛맞춤": int((picked & ~truth).sum()),
    }


drop = raw.drop_duplicates()
temp = drop["온도"].fillna(drop["온도"].median())
bad = drop["불량"] == 1
print(grade(iqr_flags(temp), bad))
# iqr_flag True False 나눠주는거
print("전부 정상 정확도", round((~bad).mean(), 3))
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ⑤ [고급] 처음부터 끝까지: 정제 -> 표시 -> 채점 -> 섞어서 우연 확인 -> 한계
# ─────────────────────────────────────────────
# [쓰는 함수]
#   drop_duplicates() -> 겹친 줄을 지운 새 표를 돌려줍니다.
#   fillna() -> 빈 칸을 주어진 값으로 채웁니다.
#   median() -> 가운데 값을 구합니다.
#   quantile() -> 작은 쪽에서 몇 % 지점의 값을 구합니다.
#   default_rng() -> 씨앗을 정해 난수 생성기를 만듭니다. 같은 씨앗이면 매번 같은 결과가 나옵니다.
#   permutation() -> 값의 순서를 마구 섞은 배열을 돌려줍니다.
#   values -> 열의 값을 줄 번호 없는 NumPy 배열로 꺼냅니다.
#   append() -> 리스트 끝에 값을 하나 더합니다.
#   np.array() -> 리스트를 NumPy 배열로 바꿉니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
#   max() -> 가장 큰 값을 구합니다.
#   sum() -> 값을 모두 더합니다. 참/거짓에 쓰면 True 의 개수가 됩니다. axis 로 방향을 정할 수 있습니다.
# [문제]
#   1) 겹친 줄을 지우고, 온도 빈 칸을 중앙값으로 채웁니다.
#   2) 온도 IQR(k=1.5) 밖 줄을 '표시'로 삼아 맞춤(표시 & 불량)을 셉니다.
#   3) 씨앗 0 의 default_rng 로 불량 열을 200번 섞고, 매번 같은 표시로 맞춤을 세어 리스트에 모읍니다.
#   4) 출력: "진짜 맞춤 A / 섞었을 때 가장 큰 맞춤 B / 섞어서 A 이상이 나온 횟수 C" 한 줄,
#      검산 줄 "맞춤+놓침 = 불량 줄 수 -> True 또는 False" 한 줄,
#      마지막에 한계 한 줄: 섞어서 A 이상이 나온 횟수 C 가 10 미만(200번의 5% 미만)이면 "이 표에서는 우연보다 낫습니다(줄 수가 16개뿐이라 일반화는 못 합니다)"
#      아니면 "우연과 구별되지 않습니다". (if 로 고릅니다)
# [예상 결과]
#   진짜 맞춤 3 / 섞었을 때 가장 큰 맞춤 3 / 섞어서 3 이상이 나온 횟수 1
#   맞춤+놓침 = 불량 줄 수 -> True
#   이 표에서는 우연보다 낫습니다(줄 수가 16개뿐이라 일반화는 못 합니다)
# [해설]
#   원리) 섞은 불량 열은 '관계가 없는 세상'입니다. 거기서도 비슷한 맞춤이 자주 나오면 내 결과는 우연일 수 있습니다.
#   함정) permutation 은 줄 번호 없는 배열이라, 표시도 .values 로 배열로 맞춰야 & 가 조용히 어긋나지 않습니다.
#   검산) 맞춤 + 놓침 은 불량 줄 수와 같아야 합니다. 한계: 줄이 16개라는 점은 결과가 뭐든 적어 둡니다.
# [풀이 자리]

drop = raw.drop_duplicates()
temp = drop["온도"].fillna(drop["온도"].median())


def iqr_flags(values, k=1.5):
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    return (values < q1 - k * iqr) | (values > q3 + k * iqr)


count = iqr_flags(temp).values
yes = drop["불량"].values == 1
real = int((count & yes).sum())
ran = np.random.default_rng(0)
# 씨앗 0 의 default_rng 로 불량 열을 200번 섞어야한다.
# default_rng() -> 씨앗을 정해 난수 생성기를 만듭니다. 같은 씨앗이면 매번 같은 결과가 나옵니다.
# permutation() -> 값의 순서를 마구 섞은 배열을 돌려줍니다.
chance = []
for i in range(200):
    # 200번 반복
    shuffled = ran.permutation(yes)
    # 불량이 1인 것만 골라서
    # 씨앗 0을 마구 섞는다
    chance.append(int((count & shuffled).sum()))
    # 섞은 것 중 True 인걸 담는다.
chance = np.array(chance)
print(
    "진짜 맞춤",
    real,
    "/ 섞었을 때 가장 큰 맞춤",
    int(chance.max()),
    "/ 섞어서",
    real,
    "이상이 나온 횟수",
    int((chance >= real).sum()),
)
print("맞춤+놓침 = 불량 줄 수 ->", real + int((~count & yes).sum()) == int(yes.sum()))
if (chance >= real).sum() < 10:
    print("이 표에서는 우연보다 낫습니다(줄 수가 16개뿐이라 일반화는 못 합니다)")
else:
    print("우연과 구별되지 않습니다")
print("=" * 60)

# =====================================================================
#  정답 모음  (다 풀고 나서 보세요)
# =====================================================================
# ── 정답 ① ──
print("[정답 ①]")
print("shape", raw.shape)
dup = int(raw.duplicated().sum())
print("겹친 줄", dup, "줄")
clean = raw.drop_duplicates()
print("지운 뒤 줄 수", len(clean))

# ── 정답 ② ──
print("[정답 ②]")
d = raw.drop_duplicates()
print("온도 빈 칸", int(d["온도"].isna().sum()))
med = d["온도"].median()
temp = d["온도"].fillna(med)
print("중앙값", med, "/ 채운 뒤 빈 칸", int(temp.isna().sum()))

# ── 정답 ③ ──
print("[정답 ③]")


def iqr_flags(values, k=1.5):
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    return (values < q1 - k * iqr) | (values > q3 + k * iqr)


d = raw.drop_duplicates()
temp = d["온도"].fillna(d["온도"].median())
flag = iqr_flags(temp)
print(pd.crosstab(flag, d["불량"]).to_string())

# ── 정답 ④ ──
print("[정답 ④]")


def grade(picked, truth):
    return {
        "맞춤": int((picked & truth).sum()),
        "놓침": int((~picked & truth).sum()),
        "헛맞춤": int((picked & ~truth).sum()),
    }


d = raw.drop_duplicates()
temp = d["온도"].fillna(d["온도"].median())
bad = d["불량"] == 1
print(grade(iqr_flags(temp), bad))
print("전부 정상 정확도", round((~bad).mean(), 3))

# ── 정답 ⑤ ──
print("[정답 ⑤]")
d = raw.drop_duplicates()
temp = d["온도"].fillna(d["온도"].median())
picked = iqr_flags(temp).values
truth = d["불량"].values == 1
real = int((picked & truth).sum())
rng = np.random.default_rng(0)
by_chance = []
for i in range(200):
    shuffled = rng.permutation(truth)
    by_chance.append(int((picked & shuffled).sum()))
by_chance = np.array(by_chance)
print(
    "진짜 맞춤",
    real,
    "/ 섞었을 때 가장 큰 맞춤",
    int(by_chance.max()),
    "/ 섞어서",
    real,
    "이상이 나온 횟수",
    int((by_chance >= real).sum()),
)
print(
    "맞춤+놓침 = 불량 줄 수 ->", real + int((~picked & truth).sum()) == int(truth.sum())
)
if (by_chance >= real).sum() < 10:
    print("이 표에서는 우연보다 낫습니다(줄 수가 16개뿐이라 일반화는 못 합니다)")
else:
    print("우연과 구별되지 않습니다")
