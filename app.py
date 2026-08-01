import streamlit as st

# --- 游戏逻辑函数 (和之前Flask版本基本一样) ---
def check_winner(board):
    # 检查行
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != "":
            return row[0]
    # 检查列
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != "":
            return board[0][col]
    # 检查对角线
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
        return board[0][2]
    # 检查平局
    if all(cell != "" for row in board for cell in row):
        return "平局"
    return None

# --- Streamlit 界面代码 ---
st.set_page_config(page_title="井字棋 · Streamlit版", page_icon="⚔️")
st.title("⚔️ 井字棋 · 对战")

# 1. 初始化游戏状态 (用 st.session_state 来保存，替代Flask的session)
if 'board' not in st.session_state:
    st.session_state.board = [["" for _ in range(3)] for _ in range(3)]
    st.session_state.current_player = "X"
    st.session_state.winner = None

board = st.session_state.board
current_player = st.session_state.current_player
winner = st.session_state.winner

# 2. 显示游戏状态
if winner:
    if winner == "平局":
        st.info("😐 平局！势均力敌！")
    else:
        st.success(f"🏆 玩家 **{winner}** 获胜！")
else:
    st.write(f"👉 轮到玩家 **{current_player}** 落子")

# 3. 绘制棋盘
# 使用st.columns创建3列布局
cols = st.columns(3)
for i in range(3):
    for j in range(3):
        # 每个格子是一个按钮，显示当前棋子或空格
        # 如果格子已有棋子或游戏已结束，则禁用按钮
        disabled = board[i][j] != "" or winner is not None
        if cols[j].button(
            board[i][j] or " ",  # 按钮文字
            key=f"{i}-{j}",      # 唯一标识
            disabled=disabled,
            use_container_width=True,
        ):
            # 按钮被点击时，更新棋盘状态
            board[i][j] = current_player
            winner = check_winner(board)
            if not winner:
                # 切换玩家
                st.session_state.current_player = "O" if current_player == "X" else "X"
            st.session_state.winner = winner
            st.session_state.board = board
            st.rerun()  # 强制刷新页面

# 4. 重置按钮
if st.button("🔄 重新开局"):
    st.session_state.board = [["" for _ in range(3)] for _ in range(3)]
    st.session_state.current_player = "X"
    st.session_state.winner = None
    st.rerun()

st.caption("基于 Streamlit · 纯Python驱动")