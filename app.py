import streamlit as st

st.set_page_config(
    page_title="校園鬼怪冒險",
    page_icon="👻"
)

st.title("👻 校園鬼怪冒險")

# 初始化遊戲狀態
if "step" not in st.session_state:
    st.session_state.step = "start"


# 開場
if st.session_state.step == "start":

    st.write(
        "深夜的學校裡，廣播突然傳來詭異的笑聲，"
        "膽小的轉學生小明獨自留在教室裡。"
    )

    st.write(
        "這時，桌上那本原本空白的筆記本竟然自己翻開了，"
        "還泛著淡淡的藍光！"
    )

    st.subheader("你要怎麼做？")

    if st.button("1️⃣ 鼓起勇氣，拿起筆記本"):
        st.session_state.step = "book"
        st.rerun()

    if st.button("2️⃣ 把筆記本合起來，往門口跑"):
        st.session_state.step = "door"
        st.rerun()


# 第一條路線
elif st.session_state.step == "book":

    st.write("你鼓起勇氣，拿起筆記本寫下你想問的話。")

    st.info("筆記本突然出現新的文字，似乎正在引導你……")

    st.subheader("你要怎麼做？")

    if st.button("1️⃣ 跟著筆記本的指標走"):
        st.session_state.step = "win1"
        st.rerun()

    if st.button("2️⃣ 把筆記本扔進垃圾桶"):
        st.session_state.step = "lose1"
        st.rerun()


# 第二條路線
elif st.session_state.step == "door":

    st.write(
        "你嚇得把筆記本合起來，"
        "轉頭往教室門口跑去。"
    )

    st.warning("門口突然出現了一個奇怪的黑影！")

    st.subheader("你要怎麼做？")

    if st.button("1️⃣ 勇敢向黑影打招呼"):
        st.session_state.step = "win2"
        st.rerun()

    if st.button("2️⃣ 衝進保健室躲藏"):
        st.session_state.step = "lose2"
        st.rerun()


# 成功結局 1
elif st.session_state.step == "win1":

    st.success("🎉 成功結局")

    st.write(
        "筆記本上浮現出你的名字，並告訴你學校大門已經自動解鎖了。"
        "你順利逃出校門，還獲得了一本會預言的魔法日記！"
    )

    st.subheader("🏆 順利逃出校園")


# 失敗結局 1
elif st.session_state.step == "lose1":

    st.error("😱 失敗結局")

    st.write(
        "筆記本突然生氣地把你的橡皮擦彈飛，"
        "教室的燈光開始狂閃。"
        "你被嚇得哇哇大哭，直到警衛伯伯巡邏把你救出去。"
    )

    st.subheader("😭 被困在學校大哭")


# 成功結局 2
elif st.session_state.step == "win2":

    st.success("🎉 成功結局")

    st.write(
        "你才剛跑到門口，就撞見一隻會飄浮的可愛貓幽靈！"
        "牠其實只是想找人陪牠玩捉迷藏。"
        "你們一起玩到天亮，還成了好朋友呢！"
    )

    st.subheader("🐱 和貓幽靈成為好友")


# 失敗結局 2
elif st.session_state.step == "lose2":

    st.error("😵 失敗結局")

    st.write(
        "你慌不擇路地衝進保健室想求救，"
        "卻不小心踩到拖把滑倒，直接華麗地摔暈在地上。"
        "直到隔天早上才被老師叫醒，糗大啦！"
    )

    st.subheader("🏥 滑倒暈倒在保健室")


# 重新開始按鈕
if st.session_state.step != "start":

    st.divider()

    if st.button("🔄 重新開始遊戲"):
        st.session_state.step = "start"
        st.rerun()