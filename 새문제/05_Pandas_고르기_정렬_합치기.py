# =====================================================================
#  05단원 새 문제 - 고르기 · 정렬 · 합치기   (초급 2 · 중급 2 · 고급 1)
# =====================================================================
#  이 단원에서 쓰는 문법
#    loc / iloc          -> 이름표로 고르기 / 번호로 고르기 (loc 만 끝을 포함)
#    불리언 마스크, & | ~ -> 조건이 만든 참·거짓 목록으로 줄 고르기, 조건 묶기
#    isin                -> 목록 안에 있는 값인지 묻기
#    sort_values / nlargest -> 줄 세우기, 큰 N개 뽑기
#    merge (how, indicator, validate) / concat -> 표 붙이기, 이어 붙이기
#  푸는 법: 각 문제 밑 [풀이 자리]에 직접 코드를 쓰고, 다 풀었으면 맨 아래 [정답 모음]과 비교하세요.
# =====================================================================

# ── 데이터 준비 (미리 실행되는 코드. 풀이 자리 아님) ──
import io
import pandas as pd

# [주의] io.StringIO(text) -> 글자 덩어리를 파일처럼 읽게 해 줍니다. 이 단원에서 안 배운 문법이지만, 데이터를 파일 없이 문제 안에 넣으려고 씁니다.
shot_text = """샷,설비ID,사이클타임,형체력,품질등급
1,DIE-A-01,28.5,310,양호
2,DIE-A-01,29.0,295,양호
3,DIE-A-01,31.2,342,주의
4,DIE-A-01,28.8,,양호
5,DIE-B-01,33.5,368,불량
6,DIE-B-01,30.4,351,주의
7,DIE-B-01,29.9,288,양호
8,DIE-B-01,34.1,380,불량
9,DIE-A-01,30.1,305,양호
10,DIE-B-01,32.0,,주의
11,DIE-C-01,27.5,300,양호
12,DIE-C-01,31.5,330,양호
13,DIE-A-01,35.0,372,불량
14,DIE-B-01,28.0,299,양호
15,DIE-C-01,33.0,345,주의
16,DIE-A-01,29.5,318,양호
"""
master_text = """설비ID,정격형체력,담당반
DIE-A-01,340,1반
DIE-B-01,360,2반
DIE-D-01,320,3반
"""
shot = pd.read_csv(io.StringIO(shot_text))  # 샷 로그: 16줄 5열 (형체력에 빈 칸 2개)
master = pd.read_csv(
    io.StringIO(master_text)
)  # 설비 대장: 3줄 3열 (DIE-C-01 은 대장에 없음)

# ─────────────────────────────────────────────
# 문제 ① [초급] loc 와 iloc 의 끝 번호
# ─────────────────────────────────────────────
# [쓰는 함수]
#   loc[a:b] -> 이름표(인덱스) a 부터 b 까지, b 도 포함해서 고릅니다.
#   iloc[a:b] -> 위치 번호 a 부터 b 앞까지, b 는 빼고 고릅니다.
# [문제]
#   shot 에서 loc[2:5] 로 고른 줄 수와 iloc[2:5] 로 고른 줄 수를 세어
#   "loc[2:5] ?줄, iloc[2:5] ?줄" 형태로 한 줄에 출력하세요.
# [예상 결과]
#   loc[2:5] 4줄, iloc[2:5] 3줄
# [해설]
#   원리) loc 는 끝을 포함하고 iloc 는 끝을 뺍니다. 함정) 같은 2:5 인데 줄 수가 다릅니다. 검산) 둘의 차이는 항상 1줄입니다.
# [풀이 자리]

count_l = len(shot.loc[2:5])
count_i = len(shot.iloc[2:5])
print(f"loc[2:5] {count_l}줄, iloc[2:5] {count_i}줄")
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ② [초급] 형체력이 큰 샷 3개
# ─────────────────────────────────────────────
# [쓰는 함수]
#   nlargest(n, 열) -> 그 열 값이 큰 줄을 n개 바로 뽑습니다. 빈 칸은 알아서 뺍니다.
#   to_string() -> 표를 줄임 없이 글자로 바꿉니다.
# [문제]
#   형체력이 가장 큰 3개 샷을 뽑아 샷, 설비ID, 형체력 세 열만 출력하세요.
# [예상 결과]
#        샷      설비ID    형체력
#   7    8  DIE-B-01  380.0
#   12  13  DIE-A-01  372.0
#   4    5  DIE-B-01  368.0
# [해설]
#   원리) nlargest 는 큰 순으로 줄을 통째로 가져옵니다. 함정) 앞쪽 번호(인덱스)는 원래 표의 번호 그대로입니다. 검산) 3줄이고 380, 372, 368 순입니다.
# [풀이 자리]

three = shot.nlargest(3, "형체력")
print(three[["샷", "설비ID", "형체력"]].to_string())
print("=" * 60)
#  to_string() -> 표를 줄임 없이 글자로 바꿉니다.

# ─────────────────────────────────────────────
# 문제 ③ [중급] 조건 묶기와 빈 칸 함정
# ─────────────────────────────────────────────
# [쓰는 함수]
#   불리언 마스크 -> 줄마다 조건에 맞는지 True/False 로 적은 목록입니다.
#   & -> 두 조건을 둘 다 만족. 조건마다 괄호가 필요합니다.
#   isin(목록) -> 목록 안에 있는 값이면 True 입니다.
#   isna() -> 빈 칸이면 True 입니다.
#   sum() -> True 를 1로 세어 더합니다.
# [문제]
#   (1) 형체력 > 300 인 줄 수, 형체력 <= 300 인 줄 수, 전체 줄 수, 빈 칸 수를
#       "300초과 ?, 300이하 ?, 전체 ?, 빈칸 ?" 로 한 줄에 출력하세요.
#   (2) 설비ID 가 DIE-A-01 또는 DIE-B-01 이면서 품질등급이 "양호"가 아닌 줄 수를
#       isin 과 & 로 구해 "점검 대상 ?줄" 로 출력하세요. (같지 않다는 !=)
# [예상 결과]
#   300초과 10, 300이하 4, 전체 16, 빈칸 2
#   점검 대상 6줄
# [해설]
#   원리) 조건 둘은 괄호로 감싸 & 로 엮습니다. 함정) 빈 칸은 "300 초과"에도 "300 이하"에도 False 라서 두 줄 수를 더해도 전체가 안 됩니다. 검산) 초과 + 이하 + 빈칸 = 전체.
# [풀이 자리]

large = (shot["형체력"] > 300).sum()
low = (shot["형체력"] <= 300).sum()
blank = shot["형체력"].isna().sum()
print(f"300 초과 {large} / 300 이하 {low} / 전체 {len(shot)} / 빈칸 {blank}")
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ④ [중급] how 에 따라 달라지는 줄 수
# ─────────────────────────────────────────────
# [쓰는 함수]
#   merge(왼쪽, 오른쪽, on=키, how=방식) -> 키 열로 짝을 맞춰 표를 옆으로 붙입니다.
#   indicator=True -> 줄이 어느 쪽에서 왔는지 _merge 열에 적어 줍니다.
#   ~ -> 조건을 뒤집습니다(반대).
#   isin(목록) -> 목록 안에 있는 값이면 True 입니다.
#   sum() -> True 를 1로 세어 더합니다.
# [문제]
#   shot 과 master 를 설비ID 로 붙이되, how="inner" 와 how="left" 의 줄 수를 구하세요.
#   left 결과에서 _merge 가 "left_only" 인 줄 수도 구하세요. (indicator=True)
#   마지막으로 merge 없이 isin 과 ~ 로 "대장에 없는 설비의 샷 수"를 세어 비교하세요.
#   "inner ?, left ?, left_only ?, 대장에없음 ?" 로 한 줄에 출력하세요.
# [예상 결과]
#   inner 13, left 16, left_only 3, 대장에없음 3
# [해설]
#   원리) how 가 줄 수를 정합니다. inner 는 짝이 있는 줄만, left 는 왼쪽을 전부 남깁니다. 함정) how 를 안 쓰면 inner 라서 짝 못 찾은 줄이 오류 없이 사라집니다. 검산) left_only 와 isin 으로 센 값이 같고, inner + left_only = left 입니다.
# [풀이 자리]

minus = pd.merge(shot, master, on="설비ID", how="inner")
plus = pd.merge(shot, master, on="설비ID", how="left", indicator=True)
# indicator=True -> 줄이 어느 쪽에서 왔는지 _merge 열에 적어 줍니다.
# indicator를 하면 _merge가 만들어짐 같이 있는건 both, 한쪽에만 있는건 left_only로 표시됨
only = (plus["_merge"] == "left_only").sum()
miss = (~shot["설비ID"].isin(master["설비ID"])).sum()
print(
    f"inner 줄 수 {len(minus)} left 줄 수 {len(plus)} left_only {only} 대장에 없음 {miss}"
)
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ⑤ [고급] 이어 붙이고, 대장 붙이고, 줄 세우고, 검산
# ─────────────────────────────────────────────
# [쓰는 함수]
#   iloc -> 번호로 줄을 나눕니다.
#   concat([표, 표], ignore_index=True) -> 같은 모양의 표를 위아래로 잇고 번호를 0부터 다시 매깁니다.
#   merge(..., how, validate, indicator) -> validate="many_to_one" 은 대장의 키가 중복이면 멈추게 합니다.
#   copy() -> 표를 복사해서 새 표로 만듭니다.
#   sort_values(열, ascending=False, kind="stable") -> 큰 순으로 줄을 세우고 같은 값은 원래 순서를 지킵니다.
#   head(n) -> 위에서 n줄만 봅니다.
#   tolist() -> 열을 파이썬 리스트로 바꿉니다.
#   to_string() -> 표를 줄임 없이 글자로 바꿉니다.
#   isna() / sum() -> 빈 칸을 세고, True 를 더합니다.
# [문제]
#   (1) shot 을 앞 8줄(iloc[:8])과 뒤 8줄(iloc[8:])로 나눴다가 concat 으로 다시 잇고,
#       줄 수가 16 이 맞는지 "이어붙임 ?줄" 로 출력하세요.
#   (2) 이은 표를 master 와 how="left", validate="many_to_one", indicator=True 로 붙이세요.
#       줄 수와 left_only 줄 수를 "붙임 ?줄, left_only ?줄" 로 출력하세요.
#   (3) 형체력이 정격형체력보다 큰 줄만 골라(copy) "초과량" 열(형체력 - 정격형체력)을 만들고,
#       초과량이 큰 순(kind="stable")으로 위 3줄을 샷, 설비ID, 초과량 열로 출력하세요.
#   (4) master 의 설비ID 를 for 로 하나씩 돌며 "설비ID 초과 ?줄" 을 출력하고,
#       합계가 초과한 줄 수 전체와 같은지 "합계 ?, 전체 ?" 로 출력하세요.
#       (정격이 빈 칸인 DIE-C-01 은 비교가 False 라서 빠집니다.)
# [예상 결과]
#   이어붙임 16줄
#   붙임 16줄, left_only 3줄
#        샷      설비ID   초과량
#   12  13  DIE-A-01  32.0
#   7    8  DIE-B-01  20.0
#   4    5  DIE-B-01   8.0
#   DIE-A-01 초과 2줄
#   DIE-B-01 초과 2줄
#   DIE-D-01 초과 0줄
#   합계 4, 전체 4
# [해설]
#   원리) 나눴다 이은 표와 대장 붙인 표 모두 줄 수로 확인합니다. 함정) 정격이 빈 칸인 DIE-C-01 샷은 "초과" 조건이 False 라서 조용히 빠집니다. 검산) 설비별 줄 수의 합 = 전체 초과 줄 수, left_only 는 DIE-C-01 샷 수입니다.
# [풀이 자리]

front = shot.iloc[:8]
back = shot.iloc[8:]
glue = pd.concat([front, back], ignore_index=True)
# 번호를 0부터 다시 메긴다
print(f"이어붙임 {len(glue)}줄")
two = pd.merge(
    glue, master, on="설비ID", how="left", validate="many_to_one", indicator=True
)
# validate="many_to_one" 은 대장의 키가 중복이면 멈추게 합니다.
only = (two["_merge"] == "left_only").sum()
print(f"붙임 {len(two)}줄 / left_only {only}줄")
copy = two[two["형체력"] > two["정격형체력"]].copy()
copy["초과량"] = copy["형체력"] - copy["정격형체력"]
three = copy.sort_values("초과량", ascending=False, kind="stable")
print(three[["샷", "설비ID", "초과량"]][0:3].to_string())
# kind = stable - 같은 값은 원래 순서를 지킵니다.

# =====================================================================
#  정답 모음  (다 풀고 나서 보세요)
# =====================================================================
# ── 정답 ① ──
print("[정답 ①]")
print(f"loc[2:5] {len(shot.loc[2:5])}줄, iloc[2:5] {len(shot.iloc[2:5])}줄")
# ── 정답 ② ──
print("[정답 ②]")
print(shot.nlargest(3, "형체력")[["샷", "설비ID", "형체력"]].to_string())
# ── 정답 ③ ──
print("[정답 ③]")
hi = shot["형체력"] > 300
lo = shot["형체력"] <= 300
print(
    f"300초과 {hi.sum()}, 300이하 {lo.sum()}, 전체 {len(shot)}, 빈칸 {shot['형체력'].isna().sum()}"
)
target = shot[
    (shot["설비ID"].isin(["DIE-A-01", "DIE-B-01"])) & (shot["품질등급"] != "양호")
]
print(f"점검 대상 {len(target)}줄")
# ── 정답 ④ ──
print("[정답 ④]")
inner = pd.merge(shot, master, on="설비ID", how="inner")
left = pd.merge(shot, master, on="설비ID", how="left", indicator=True)
lonly = (left["_merge"] == "left_only").sum()
miss = (~shot["설비ID"].isin(master["설비ID"])).sum()
print(f"inner {len(inner)}, left {len(left)}, left_only {lonly}, 대장에없음 {miss}")
# ── 정답 ⑤ ──
print("[정답 ⑤]")
back = pd.concat([shot.iloc[:8], shot.iloc[8:]], ignore_index=True)
print(f"이어붙임 {len(back)}줄")
full = pd.merge(
    back, master, on="설비ID", how="left", validate="many_to_one", indicator=True
)
print(f"붙임 {len(full)}줄, left_only {(full['_merge'] == 'left_only').sum()}줄")
over = full[full["형체력"] > full["정격형체력"]].copy()
over["초과량"] = over["형체력"] - over["정격형체력"]
top = over.sort_values("초과량", ascending=False, kind="stable")
print(top[["샷", "설비ID", "초과량"]].head(3).to_string())
total = 0
for eq in master["설비ID"].tolist():
    n = (over["설비ID"] == eq).sum()
    print(f"{eq} 초과 {n}줄")
    total += n
print(f"합계 {total}, 전체 {len(over)}")
