import streamlit as st

# 1. 기본 데이터 및 목표 설정
ex = ["걷기", "수영", "자전거"]
cal = [100, 300, 200]
target = 900

# 스트림릿 앱 제목 및 안내
st.title("🏃‍♂️ 운동 칼로리 계산기 앱")
st.markdown(f"오늘의 목표 칼로리는 **{target} kcal** 입니다!")

# 운동 정보 표로 깔끔하게 보여주기
st.subheader("🏋️‍♂️ 운동별 분당 소모 칼로리")
st.table({
    "운동 이름": ex,
    "분당 소모량 (kcal)": cal
})

st.divider()

# 2. 사용자 입력 받기 (웹 화면에서는 3개의 입력을 한 번에 받도록 폼 구성)
st.subheader("📅 오늘 한 운동 입력하기")

total = 0

# 사용자가 입력하기 편하도록 3개의 입력 칸을 반복문으로 생성
with st.form(key='exercise_form'):
    for i in range(3):
        st.write(f"### {i+1}번째 운동")
        
        # 원본의 '운동 번호' 대신, 웹 앱에 걸맞게 '선택 박스'로 직관성을 높였습니다.
        # 선택박스 맨 위에 '선택 안 함(종료)'을 두어 원본 코드의 0번 입력(break) 효과를 냈습니다.
        selected_ex = st.selectbox(
            f"운동 종류를 선택하세요 ({i+1})", 
            ["선택 안 함 (종료)"] + ex, 
            key=f"ex_{i}"
        )
        
        time = st.number_input(
            f"운동 시간(분)을 입력하세요 ({i+1})", 
            min_value=0, 
            value=0, 
            step=5, 
            key=f"time_{i}"
        )
        
        # '선택 안 함'을 고르면 뒤의 입력은 무시하고 루프를 빠져나갑니다 (기존의 if num==0: break 로직)
        if selected_ex == "선택 안 함 (종료)":
            break
            
        # 선택한 운동의 인덱스를 찾아 칼로리 계산
        idx = ex.index(selected_ex)
        total += cal[idx] * time
        
    # 결과 제출 버튼
    submit_button = st.form_submit_button(label='🔥 칼로리 계산하기')

# 3. 결과 출력 (버튼을 눌렀을 때 작동)
if submit_button:
    st.divider()
    st.subheader("📊 운동 결과")
    
    if total >= target:
        # 목표 달성 시 초록색 성공 메시지
        st.success(f"🎉 운동 성공! 총 {total} kcal 소모했습니다. (목표 {target} kcal 완료!)")
        st.balloons() # 축하 효과 효과음/모션
    else:
        # 목표 미달 시 주황색(경고) 메시지
        st.warning(f"😢 운동 실패... 총 {total} kcal 소모했습니다. (목표 {target} kcal까지 {target-total}kcal 남음)")