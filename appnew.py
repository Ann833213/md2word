import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="配方法一步一步練習｜無限出題互動版",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 隱藏 Streamlit 預設的上下留白、頁首與頁尾，讓網頁滿版呈現
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .block-container {
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        padding-left: 0rem !important;
        padding-right: 0rem !important;
        max-width: 100% !important;
    }
    iframe {
        display: block;
        width: 100%;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

HTML_APP = r"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>配方法一步一步互動練習（無限出題版）</title>
<style>
  :root {
    --bg-cream: #FFFDF7;
    --mint: #D8F3DC;
    --mint-dark: #40916C;
    --mint-border: #95D5B2;
    --sky: #E0F4FF;
    --sky-dark: #0077B6;
    --sky-border: #90E0EF;
    --peach: #FFEDDF;
    --peach-dark: #D97706;
    --peach-border: #FCD5CE;
    --lavender: #F3E8FF;
    --lavender-dark: #7E22CE;
    --lavender-border: #D8B4FE;
    --pink-soft: #FFE5EC;
    --pink-dark: #C9184A;
    --text-main: #2B2D42;
    --text-muted: #6C757D;
  }

  * {
    box-sizing: border-box;
    font-family: "BiauKai", "DFKai-SB", "標楷體", "Noto Sans TC", "Microsoft JhengHei", sans-serif;
  }

  body {
    margin: 0;
    padding: 20px 16px 60px;
    background-color: var(--bg-cream);
    background-image: radial-gradient(#E2ECE9 1.5px, transparent 1.5px);
    background-size: 24px 24px;
    color: var(--text-main);
  }

  .container {
    max-width: 880px;
    margin: 0 auto;
  }

  /* 頂部標題卡片 */
  .header-card {
    background: linear-gradient(135deg, var(--mint) 0%, var(--sky) 100%);
    border: 3px solid var(--mint-border);
    border-radius: 24px;
    padding: 22px 26px;
    text-align: center;
    box-shadow: 0 8px 20px rgba(64, 145, 108, 0.12);
    margin-bottom: 20px;
    position: relative;
  }

  .header-card h1 {
    margin: 0;
    font-size: 2.1rem;
    color: #1B4332;
    letter-spacing: 2px;
  }

  .header-card p {
    margin: 8px 0 0;
    font-size: 1.15rem;
    color: #2D6A4F;
  }

  /* 頂部控制列：模式與題型選擇 */
  .control-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    justify-content: space-between;
    align-items: center;
    background: #FFFFFF;
    border: 2px solid #E9ECEF;
    border-radius: 18px;
    padding: 12px 16px;
    margin-bottom: 18px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.04);
  }

  .mode-tabs {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }

  .tab-btn {
    border: 2px solid var(--sky-border);
    background: #F8FCFF;
    color: var(--sky-dark);
    padding: 8px 14px;
    border-radius: 12px;
    font-size: 1.05rem;
    font-weight: bold;
    cursor: pointer;
    transition: all 0.2s;
  }

  .tab-btn:hover {
    background: var(--sky);
    transform: translateY(-1px);
  }

  .tab-btn.active {
    background: var(--sky-dark);
    color: #FFFFFF;
    border-color: var(--sky-dark);
    box-shadow: 0 3px 8px rgba(0, 119, 182, 0.25);
  }

  .stats-pill {
    display: flex;
    align-items: center;
    gap: 12px;
    background: var(--lavender);
    border: 2px solid var(--lavender-border);
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 1.05rem;
    font-weight: bold;
    color: var(--lavender-dark);
  }

  /* 題型過濾與無限出題區 */
  .generator-panel {
    background: #FFFFFF;
    border: 2.5px solid var(--peach-border);
    border-radius: 20px;
    padding: 16px 20px;
    margin-bottom: 20px;
    box-shadow: 0 4px 14px rgba(217, 119, 6, 0.06);
  }

  .level-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 12px;
  }

  .chip {
    padding: 6px 13px;
    border-radius: 10px;
    border: 2px solid #E2E8F0;
    background: #F8FAFC;
    color: #475569;
    font-size: 0.98rem;
    font-weight: bold;
    cursor: pointer;
    transition: all 0.15s;
  }

  .chip.active {
    background: var(--peach);
    border-color: #F59E0B;
    color: #B45309;
  }

  .action-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
    justify-content: space-between;
  }

  .btn-new-q {
    background: linear-gradient(135deg, #52B788 0%, #40916C 100%);
    color: white;
    border: none;
    padding: 10px 20px;
    border-radius: 14px;
    font-size: 1.15rem;
    font-weight: bold;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(64, 145, 108, 0.25);
    transition: transform 0.15s, box-shadow 0.15s;
  }

  .btn-new-q:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 14px rgba(64, 145, 108, 0.35);
  }

  .btn-cheat {
    background: var(--lavender);
    color: var(--lavender-dark);
    border: 2px solid var(--lavender-border);
    padding: 8px 15px;
    border-radius: 12px;
    font-size: 1.02rem;
    font-weight: bold;
    cursor: pointer;
  }

  /* 公式小抄收合區 */
  .cheat-sheet {
    display: none;
    background: #FAF5FF;
    border: 2px dashed var(--lavender-border);
    border-radius: 16px;
    padding: 14px 18px;
    margin-top: 12px;
    font-size: 1.05rem;
    line-height: 1.7;
  }

  .cheat-sheet.open {
    display: block;
  }

  /* 題目主卡片 */
  .problem-banner {
    background: var(--sky);
    border: 3px solid var(--sky-border);
    border-radius: 22px;
    padding: 20px 24px;
    margin-bottom: 20px;
    text-align: center;
    box-shadow: 0 6px 16px rgba(0, 119, 182, 0.08);
  }

  .problem-badge {
    display: inline-block;
    background: #FFFFFF;
    color: var(--sky-dark);
    border: 2px solid var(--sky-border);
    padding: 4px 14px;
    border-radius: 999px;
    font-size: 1rem;
    font-weight: bold;
    margin-bottom: 8px;
  }

  .problem-desc {
    font-size: 1.15rem;
    color: #023E8A;
    margin-bottom: 8px;
    font-weight: bold;
  }

  .math-display {
    font-size: 1.85rem;
    font-weight: bold;
    color: #1D3557;
    letter-spacing: 1px;
    padding: 6px 0;
  }

  /* 步驟卡片 */
  .step-card {
    background: #FFFFFF;
    border: 2.5px solid #E2E8F0;
    border-radius: 20px;
    padding: 18px 22px;
    margin-bottom: 16px;
    transition: all 0.25s;
    box-shadow: 0 4px 12px rgba(0,0,0,0.03);
  }

  .step-card.active {
    border-color: #F59E0B;
    box-shadow: 0 6px 18px rgba(245, 158, 11, 0.12);
  }

  .step-card.done {
    border-color: var(--mint-border);
    background: #F6FFF8;
  }

  .step-card.locked {
    opacity: 0.55;
    background: #F8FAFC;
    pointer-events: none;
  }

  .step-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
  }

  .step-title {
    font-size: 1.18rem;
    font-weight: bold;
    color: var(--peach-dark);
  }

  .step-card.done .step-title {
    color: var(--mint-dark);
  }

  /* 算式與內嵌輸入框排版 */
  .equation-line {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: 8px;
    font-size: 1.55rem;
    font-weight: bold;
    padding: 12px;
    background: #FFFDF9;
    border-radius: 14px;
    border: 1.5px solid #F1F5F9;
    margin-bottom: 14px;
  }

  .math-input {
    width: 82px;
    height: 44px;
    text-align: center;
    font-size: 1.35rem;
    font-weight: bold;
    color: #1E293B;
    border: 2.5px solid #94A3B8;
    border-radius: 10px;
    background: #FFFFFF;
    outline: none;
    transition: all 0.2s;
  }

  .math-input:focus {
    border-color: var(--sky-dark);
    box-shadow: 0 0 0 3px rgba(0, 119, 182, 0.2);
    background: #F0F9FF;
  }

  .math-input.correct {
    border-color: #2D6A4F;
    background: #D8F3DC;
    color: #1B4332;
  }

  .math-input.wrong {
    border-color: #E63946;
    background: #FFE5EC;
    color: #9B2226;
  }

  /* 分數與根號 CSS 結構 */
  .frac {
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    vertical-align: middle;
    margin: 0 3px;
    font-size: 0.85em;
  }

  .frac > span:first-child {
    border-bottom: 2.5px solid currentColor;
    padding: 0 4px 2px;
    line-height: 1.1;
  }

  .frac > span:last-child {
    padding: 2px 4px 0;
    line-height: 1.1;
  }

  .sqrt-wrap {
    display: inline-flex;
    align-items: center;
  }

  .sqrt-sign {
    font-size: 1.3em;
    margin-right: 1px;
  }

  .sqrt-body {
    border-top: 2.5px solid currentColor;
    padding: 2px 6px 0 4px;
    display: inline-flex;
    align-items: center;
  }

  sup {
    font-size: 0.65em;
    vertical-align: super;
  }

  /* 步驟按鈕群 */
  .step-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    justify-content: center;
  }

  .btn-check {
    background: var(--sky-dark);
    color: white;
    border: none;
    padding: 8px 20px;
    border-radius: 12px;
    font-size: 1.08rem;
    font-weight: bold;
    cursor: pointer;
  }

  .btn-check:hover {
    background: #005F92;
  }

  .btn-hint {
    background: #FEF3C7;
    color: #B45309;
    border: 1.5px solid #FCD34D;
    padding: 8px 14px;
    border-radius: 12px;
    font-size: 1.02rem;
    font-weight: bold;
    cursor: pointer;
  }

  .btn-sol {
    background: #F1F5F9;
    color: #475569;
    border: 1.5px solid #CBD5E1;
    padding: 8px 14px;
    border-radius: 12px;
    font-size: 1.02rem;
    font-weight: bold;
    cursor: pointer;
  }

  .feedback-box {
    margin-top: 12px;
    padding: 10px 14px;
    border-radius: 12px;
    font-size: 1.08rem;
    font-weight: bold;
    display: none;
    text-align: center;
  }

  .feedback-box.ok {
    display: block;
    background: var(--mint);
    color: #1B4332;
    border: 1.5px solid var(--mint-border);
  }

  .feedback-box.err {
    display: block;
    background: var(--pink-soft);
    color: var(--pink-dark);
    border: 1.5px solid #FFB3C1;
  }

  .feedback-box.hint {
    display: block;
    background: #FFFBEB;
    color: #92400E;
    border: 1.5px solid #FDE68A;
  }

  /* 整題完成慶祝卡 */
  .complete-banner {
    display: none;
    background: linear-gradient(135deg, #D8F3DC 0%, #FFF3B0 100%);
    border: 3px solid #52B788;
    border-radius: 22px;
    padding: 22px;
    text-align: center;
    margin-top: 20px;
    animation: popIn 0.35s ease-out;
  }

  .complete-banner.show {
    display: block;
  }

  @keyframes popIn {
    0% { transform: scale(0.92); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
  }
</style>
</head>
<body>
<div class="container">
  <div class="header-card">
    <h1>🧮 配方法一步一步互動練習</h1>
    <p>支援經典 6 題與無限隨機出題！填寫算式空格並按 Enter 或檢查鍵即時對答案</p>
  </div>

  <!-- 模式切換與得分統計 -->
  <div class="control-bar">
    <div class="mode-tabs">
      <button class="tab-btn active" id="modeInfiniteBtn" onclick="switchMode('infinite')">🎲 無限隨機出題模式</button>
      <button class="tab-btn" id="modeClassicBtn" onclick="switchMode('classic')">📚 講義經典 6 題模式</button>
    </div>
    <div class="stats-pill">
      <span>🏆 累計完成：<strong id="solvedCount">0</strong> 題</span>
      <span>🔥 連勝：<strong id="streakCount">0</strong></span>
    </div>
  </div>

  <!-- 出題控制面板 -->
  <div class="generator-panel">
    <div id="infiniteControls">
      <div style="font-weight:bold; margin-bottom:8px; color:#B45309;">選擇隨機出題題型：</div>
      <div class="level-chips">
        <button class="chip active" data-type="all" onclick="selectType('all', this)">🌈 全部題型隨機</button>
        <button class="chip" data-type="eq_int" onclick="selectType('eq_int', this)">① 首項為 1（整數解）</button>
        <button class="chip" data-type="eq_sqrt" onclick="selectType('eq_sqrt', this)">② 首項為 1（根號解）</button>
        <button class="chip" data-type="eq_a" onclick="selectType('eq_a', this)">③ 首項係數不為 1</button>
        <button class="chip" data-type="eq_frac" onclick="selectType('eq_frac', this)">④ 分數係數挑戰</button>
        <button class="chip" data-type="fn_pos" onclick="selectType('fn_pos', this)">⑤ 二次函數頂點式（基礎）</button>
        <button class="chip" data-type="fn_neg" onclick="selectType('fn_neg', this)">⑥ 二次函數頂點式（負係數）</button>
      </div>
      <div class="action-row">
        <button class="btn-new-q" onclick="generateNewInfiniteQuestion()">✨ 產生新題目（無限出題）</button>
        <button class="btn-cheat" onclick="toggleCheat()">📖 公式小抄</button>
      </div>
    </div>

    <div id="classicControls" style="display:none;">
      <div style="font-weight:bold; margin-bottom:8px; color:#0077B6;">選擇講義經典練習題：</div>
      <div class="level-chips" id="classicChips">
        <button class="chip active" onclick="loadClassic(0, this)">第 1 題：x² - 6x - 7 = 0</button>
        <button class="chip" onclick="loadClassic(1, this)">第 2 題：x² + 4x - 1 = 0</button>
        <button class="chip" onclick="loadClassic(2, this)">第 3 題：3x² - 12x + 6 = 0</button>
        <button class="chip" onclick="loadClassic(3, this)">第 4 題：2x² + 3x - 2 = 0</button>
        <button class="chip" onclick="loadClassic(4, this)">第 5 題：y = x² - 8x + 19</button>
        <button class="chip" onclick="loadClassic(5, this)">第 6 題：y = -2x² - 12x - 13</button>
      </div>
      <div class="action-row">
        <span style="color:#64748B; font-size:0.98rem;">💡 提示：每題空格支援分數（如 <code>3/2</code>）與等值小數！</span>
        <button class="btn-cheat" onclick="toggleCheat()">📖 公式小抄</button>
      </div>
    </div>

    <div class="cheat-sheet" id="cheatSheet">
      <strong>1. 一元二次方程式配方法（首項係數化為 1）：</strong><br>
      x<sup>2</sup> + bx + (b/2)<sup>2</sup> = (x + b/2)<sup>2</sup><br>
      <strong>2. 二次函數頂點式：</strong><br>
      y = a(x - h)<sup>2</sup> + k &nbsp;👉&nbsp; 頂點座標為 <strong>(h, k)</strong>，對稱軸為 <strong>x = h</strong>（注意括號內變號！）
    </div>
  </div>

  <!-- 題目顯示區 -->
  <div class="problem-banner">
    <div class="problem-badge" id="qBadge">題型標籤</div>
    <div class="problem-desc" id="qDesc">題目說明</div>
    <div class="math-display" id="qPrompt"></div>
  </div>

  <!-- 步驟互動區 -->
  <div id="stepsContainer"></div>

  <!-- 完成慶祝區 -->
  <div class="complete-banner" id="completeBanner">
    <h2 style="margin:0 0 8px; color:#1B4332;">🎉 太厲害了！這題配方法完全過關！</h2>
    <p style="margin:0 0 14px; font-size:1.1rem; color:#2D6A4F;" id="completeSubText">準備好挑戰下一題了嗎？</p>
    <button class="btn-new-q" id="nextActionBtn" onclick="handleNextAction()">➡️ 繼續下一題</button>
  </div>
</div>

<script>
// 工具函式：數學排版 HTML 生成
function fracHTML(num, den) {
  return `<span class="frac"><span>${num}</span><span>${den}</span></span>`;
}
function sqrtHTML(inner) {
  return `<span class="sqrt-wrap"><span class="sqrt-sign">√</span><span class="sqrt-body">${inner}</span></span>`;
}
function inputHTML(stepIdx, fieldIdx, placeholder = "?") {
  return `<input type="text" class="math-input" id="inp_${stepIdx}_${fieldIdx}" placeholder="${placeholder}" autocomplete="off" onkeydown="if(event.key==='Enter') checkStep(${stepIdx})">`;
}

// 數值解析（支援整數、小數、分數如 -3/4）
function parseVal(str) {
  if (!str) return null;
  const s = str.trim().replace(/\s+/g, '');
  if (s === '') return null;
  if (s.includes('/')) {
    const parts = s.split('/');
    if (parts.length !== 2) return null;
    const n = Number(parts[0]);
    const d = Number(parts[1]);
    if (isNaN(n) || isNaN(d) || d === 0) return null;
    return n / d;
  }
  const num = Number(s);
  return isNaN(num) ? null : num;
}

function isClose(a, b) {
  return a !== null && b !== null && Math.abs(a - b) < 1e-6;
}

// 經典 6 題定義
const CLASSIC_QUESTIONS = [
  {
    badge: "第 1 題【基礎：首項係數為 1，整數根】",
    desc: "請利用配方法求解下列一元二次方程式：",
    prompt: "x<sup>2</sup> - 6x - 7 = 0",
    steps: [
      {
        title: "步驟 1：將常數項移到等號右邊",
        html: () => `x<sup>2</sup> - 6x = ${inputHTML(0, 0)}`,
        answers: ["7"],
        hint: "把左邊的 -7 移到等號右邊時，記得變號成 +7！",
        solText: "x² - 6x = 7"
      },
      {
        title: "步驟 2：兩邊同加「一次項係數一半的平方」",
        html: () => `x<sup>2</sup> - 6x + ${inputHTML(1, 0)} = 7 + ${inputHTML(1, 1)}`,
        answers: ["9", "9"],
        hint: "一次項係數 -6 的一半是 -3，平方為 (-3)² = 9。",
        solText: "x² - 6x + 9 = 7 + 9"
      },
      {
        title: "步驟 3：化為完全平方式並合併右邊",
        html: () => `(x - ${inputHTML(2, 0)})<sup>2</sup> = ${inputHTML(2, 1)}`,
        answers: ["3", "16"],
        hint: "左邊寫成 (x - 3)²，右邊計算 7 + 9 = 16。",
        solText: "(x - 3)² = 16"
      },
      {
        title: "步驟 4：兩邊開根號並移項求出兩根（順序可互換）",
        html: () => `x - 3 = ±4 &nbsp;⇒&nbsp; x = ${inputHTML(3, 0)} 或 ${inputHTML(3, 1)}`,
        answers: ["7", "-1"],
        unordered: true,
        hint: "x = 3 ± 4，分別算出 3 + 4 = 7 與 3 - 4 = -1。",
        solText: "x = 7 或 -1"
      }
    ]
  },
  {
    badge: "第 2 題【基礎：首項係數為 1，根號解】",
    desc: "請利用配方法求解下列一元二次方程式：",
    prompt: "x<sup>2</sup> + 4x - 1 = 0",
    steps: [
      {
        title: "步驟 1：將常數項移到等號右邊",
        html: () => `x<sup>2</sup> + 4x = ${inputHTML(0, 0)}`,
        answers: ["1"],
        hint: "-1 移到等號右邊會變成 +1。",
        solText: "x² + 4x = 1"
      },
      {
        title: "步驟 2：兩邊配方（同加一次項係數一半的平方）",
        html: () => `x<sup>2</sup> + 4x + ${inputHTML(1, 0)} = 1 + ${inputHTML(1, 1)}`,
        answers: ["4", "4"],
        hint: "4 的一半是 2，平方為 2² = 4。",
        solText: "x² + 4x + 4 = 1 + 4"
      },
      {
        title: "步驟 3：化為完全平方式",
        html: () => `(x + ${inputHTML(2, 0)})<sup>2</sup> = ${inputHTML(2, 1)}`,
        answers: ["2", "5"],
        hint: "左邊為 (x + 2)²，右邊為 1 + 4 = 5。",
        solText: "(x + 2)² = 5"
      },
      {
        title: "步驟 4：兩邊開根號並移項求解",
        html: () => `x = ${inputHTML(3, 0)} ± ${sqrtHTML(inputHTML(3, 1))}`,
        answers: ["-2", "5"],
        hint: "x + 2 = ±√5，把 +2 移項到右邊變成 -2。",
        solText: "x = -2 ± √5"
      }
    ]
  },
  {
    badge: "第 3 題【進階：首項係數不為 1，可整除】",
    desc: "請利用配方法求解下列一元二次方程式：",
    prompt: "3x<sup>2</sup> - 12x + 6 = 0",
    steps: [
      {
        title: "步驟 1：移常數項並同除以首項係數 3",
        html: () => `x<sup>2</sup> - ${inputHTML(0, 0)}x = ${inputHTML(0, 1)}`,
        answers: ["4", "-2"],
        hint: "先移項得 3x² - 12x = -6，再同除以 3 得 x² - 4x = -2。",
        solText: "x² - 4x = -2"
      },
      {
        title: "步驟 2：兩邊同加「一次項係數一半的平方」",
        html: () => `x<sup>2</sup> - 4x + ${inputHTML(1, 0)} = -2 + ${inputHTML(1, 1)}`,
        answers: ["4", "4"],
        hint: "-4 的一半是 -2，平方為 (-2)² = 4。",
        solText: "x² - 4x + 4 = -2 + 4"
      },
      {
        title: "步驟 3：化為完全平方式",
        html: () => `(x - ${inputHTML(2, 0)})<sup>2</sup> = ${inputHTML(2, 1)}`,
        answers: ["2", "2"],
        hint: "左邊為 (x - 2)²，右邊為 -2 + 4 = 2。",
        solText: "(x - 2)² = 2"
      },
      {
        title: "步驟 4：開根號並移項求解",
        html: () => `x = ${inputHTML(3, 0)} ± ${sqrtHTML(inputHTML(3, 1))}`,
        answers: ["2", "2"],
        hint: "x - 2 = ±√2，移項得 x = 2 ± √2。",
        solText: "x = 2 ± √2"
      }
    ]
  },
  {
    badge: "第 4 題【挑戰：出現分數係數】",
    desc: "請利用配方法求解下列一元二次方程式（可直接輸入分數如 3/2）：",
    prompt: "2x<sup>2</sup> + 3x - 2 = 0",
    steps: [
      {
        title: "步驟 1：移常數項並同除以首項係數 2",
        html: () => `x<sup>2</sup> + ${inputHTML(0, 0, "分數")}x = ${inputHTML(0, 1)}`,
        answers: ["3/2", "1"],
        hint: "2x² + 3x = 2 兩邊同除以 2，得到 x² + (3/2)x = 1。",
        solText: "x² + (3/2)x = 1"
      },
      {
        title: "步驟 2：兩邊配方（加一次項係數一半的平方）",
        html: () => `x<sup>2</sup> + ${fracHTML(3, 2)}x + ${inputHTML(1, 0, "分數")} = 1 + ${inputHTML(1, 1, "分數")}`,
        answers: ["9/16", "9/16"],
        hint: "3/2 的一半是 3/4，平方為 (3/4)² = 9/16。",
        solText: "x² + (3/2)x + 9/16 = 1 + 9/16"
      },
      {
        title: "步驟 3：化為完全平方式並通分合併",
        html: () => `(x + ${inputHTML(2, 0, "分數")})<sup>2</sup> = ${inputHTML(2, 1, "分數")}`,
        answers: ["3/4", "25/16"],
        hint: "左邊為 (x + 3/4)²；右邊 1 + 9/16 = 25/16。",
        solText: "(x + 3/4)² = 25/16"
      },
      {
        title: "步驟 4：開根號並移項求出兩根（順序可互換）",
        html: () => `x + ${fracHTML(3, 4)} = ±${fracHTML(5, 4)} &nbsp;⇒&nbsp; x = ${inputHTML(3, 0)} 或 ${inputHTML(3, 1)}`,
        answers: ["1/2", "-2"],
        unordered: true,
        hint: "x = -3/4 + 5/4 = 1/2；另一解 x = -3/4 - 5/4 = -2。",
        solText: "x = 1/2 或 -2"
      }
    ]
  },
  {
    badge: "第 5 題【函數基礎：首項係數為 1，求頂點式】",
    desc: "請將二次函數化為頂點式，並判讀頂點座標與對稱軸：",
    prompt: "y = x<sup>2</sup> - 8x + 19",
    steps: [
      {
        title: "步驟 1：括號內配方，括號外減去等量數值維持平衡",
        html: () => `y = (x<sup>2</sup> - 8x + ${inputHTML(0, 0)}) + 19 - ${inputHTML(0, 1)}`,
        answers: ["16", "16"],
        hint: "-8 的一半是 -4，平方為 16。括號內加 16，外面減 16。",
        solText: "y = (x² - 8x + 16) + 19 - 16"
      },
      {
        title: "步驟 2：整理成二次函數頂點式",
        html: () => `y = (x - ${inputHTML(1, 0)})<sup>2</sup> + ${inputHTML(1, 1)}`,
        answers: ["4", "3"],
        hint: "y = (x - 4)² + (19 - 16) = (x - 4)² + 3。",
        solText: "y = (x - 4)² + 3"
      },
      {
        title: "步驟 3：判讀頂點座標與對稱軸",
        html: () => `頂點座標：( ${inputHTML(2, 0)} , ${inputHTML(2, 1)} ) ，對稱軸：x = ${inputHTML(2, 2)}`,
        answers: ["4", "3", "4"],
        hint: "頂點為 (4, 3)，對稱軸為 x = 4。",
        solText: "頂點 (4, 3)，對稱軸 x = 4"
      }
    ]
  },
  {
    badge: "第 6 題【函數進階：首項係數為負數，求頂點式】",
    desc: "請將二次函數化為頂點式，並判讀頂點座標與對稱軸：",
    prompt: "y = -2x<sup>2</sup> - 12x - 13",
    steps: [
      {
        title: "步驟 1：前兩項提出首項係數 -2（注意括號內變號！）",
        html: () => `y = -2(x<sup>2</sup> + ${inputHTML(0, 0)}x) - 13`,
        answers: ["6"],
        hint: "-12x 提出 -2 後，負負得正變成 +6x！",
        solText: "y = -2(x² + 6x) - 13"
      },
      {
        title: "步驟 2：括號內配方，外面平衡（小心乘上係數 -2）",
        html: () => `y = -2(x<sup>2</sup> + 6x + ${inputHTML(1, 0)}) - 13 + ${inputHTML(1, 1)}`,
        answers: ["9", "18"],
        hint: "括號內加 3² = 9，乘上外面的 -2 其實是減了 18，所以後面要加回 18！",
        solText: "y = -2(x² + 6x + 9) - 13 + 18"
      },
      {
        title: "步驟 3：整理成二次函數頂點式",
        html: () => `y = -2(x + ${inputHTML(2, 0)})<sup>2</sup> + ${inputHTML(2, 1)}`,
        answers: ["3", "5"],
        hint: "y = -2(x + 3)² + (-13 + 18) = -2(x + 3)² + 5。",
        solText: "y = -2(x + 3)² + 5"
      },
      {
        title: "步驟 4：判讀頂點座標與對稱軸（小心 x 座標正負號！）",
        html: () => `頂點座標：( ${inputHTML(3, 0)} , ${inputHTML(3, 1)} ) ，對稱軸：x = ${inputHTML(3, 2)}`,
        answers: ["-3", "5", "-3"],
        hint: "令 x + 3 = 0 得頂點 x = -3；頂點 y = 5。",
        solText: "頂點 (-3, 5)，對稱軸 x = -3"
      }
    ]
  }
];

// 隨機亂數輔助
function randInt(min, max) {
  return Math.floor(Math.random() * (max - min + 1)) + min;
}
function randChoice(arr) {
  return arr[Math.floor(Math.random() * arr.length)];
}
function gcd(a, b) {
  a = Math.abs(a); b = Math.abs(b);
  while (b) { [a, b] = [b, a % b]; }
  return a;
}
function simplifyFrac(num, den) {
  if (den < 0) { num = -num; den = -den; }
  const g = gcd(num, den);
  return [num / g, den / g];
}
function formatTerm(coeff, variable = "", isFirst = false) {
  if (coeff === 0) return "";
  const sign = coeff > 0 ? (isFirst ? "" : " + ") : (isFirst ? "-" : " - ");
  const absC = Math.abs(coeff);
  const numStr = (absC === 1 && variable !== "") ? "" : absC;
  return `${sign}${numStr}${variable}`;
}

// 無限出題引擎：6 大題型動態產生器
function createDynamicQuestion(type) {
  const chosenType = type === "all"
    ? randChoice(["eq_int", "eq_sqrt", "eq_a", "eq_frac", "fn_pos", "fn_neg"])
    : type;

  // ① 首項係數為 1，整數根：(x - h)^2 = d^2
  if (chosenType === "eq_int") {
    const h = randChoice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]);
    const d = randInt(1, 5);
    const b = -2 * h;
    const c = h * h - d * d;
    const r1 = h + d;
    const r2 = h - d;
    const rhs1 = -c;
    const sq = h * h;
    const rhs2 = d * d;
    const innerSign = h > 0 ? "-" : "+";
    const absH = Math.abs(h);

    return {
      badge: "🎲 無限出題｜① 首項為 1（整數解）",
      desc: "請利用配方法求解下列一元二次方程式：",
      prompt: `x<sup>2</sup>${formatTerm(b, "x")}${formatTerm(c)} = 0`,
      steps: [
        {
          title: "步驟 1：將常數項移到等號右邊",
          html: () => `x<sup>2</sup>${formatTerm(b, "x")} = ${inputHTML(0, 0)}`,
          answers: [String(rhs1)],
          hint: `把常數項 ${c} 移到等號右邊，變號為 ${rhs1}。`,
          solText: `x²${formatTerm(b, "x")} = ${rhs1}`
        },
        {
          title: "步驟 2：兩邊同加「一次項係數一半的平方」",
          html: () => `x<sup>2</sup>${formatTerm(b, "x")} + ${inputHTML(1, 0)} = ${rhs1} + ${inputHTML(1, 1)}`,
          answers: [String(sq), String(sq)],
          hint: `一次項係數 ${b} 的一半是 ${b / 2}，平方為 ${sq}。`,
          solText: `兩邊同加 ${sq}`
        },
        {
          title: "步驟 3：化為完全平方式並合併右邊",
          html: () => `(x ${innerSign} ${inputHTML(2, 0)})<sup>2</sup> = ${inputHTML(2, 1)}`,
          answers: [String(absH), String(rhs2)],
          hint: `左邊為 (x ${innerSign} ${absH})²，右邊為 ${rhs1} + ${sq} = ${rhs2}。`,
          solText: `(x ${innerSign} ${absH})² = ${rhs2}`
        },
        {
          title: "步驟 4：開根號並移項求出兩根（順序可互換）",
          html: () => `x ${innerSign} ${absH} = ±${d} &nbsp;⇒&nbsp; x = ${inputHTML(3, 0)} 或 ${inputHTML(3, 1)}`,
          answers: [String(r1), String(r2)],
          unordered: true,
          hint: `x = ${h} ± ${d}，兩根為 ${r1} 與 ${r2}。`,
          solText: `x = ${r1} 或 ${r2}`
        }
      ]
    };
  }

  // ② 首項係數為 1，根號解：(x - h)^2 = k (非完全平方)
  if (chosenType === "eq_sqrt") {
    const h = randChoice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]);
    const k = randChoice([2, 3, 5, 6, 7, 10, 11, 13]);
    const b = -2 * h;
    const c = h * h - k;
    const rhs1 = -c;
    const sq = h * h;
    const innerSign = h > 0 ? "-" : "+";
    const absH = Math.abs(h);

    return {
      badge: "🎲 無限出題｜② 首項為 1（根號解）",
      desc: "請利用配方法求解下列一元二次方程式：",
      prompt: `x<sup>2</sup>${formatTerm(b, "x")}${formatTerm(c)} = 0`,
      steps: [
        {
          title: "步驟 1：將常數項移到等號右邊",
          html: () => `x<sup>2</sup>${formatTerm(b, "x")} = ${inputHTML(0, 0)}`,
          answers: [String(rhs1)],
          hint: `常數項 ${c} 移項變號為 ${rhs1}。`,
          solText: `x²${formatTerm(b, "x")} = ${rhs1}`
        },
        {
          title: "步驟 2：兩邊同加「一次項係數一半的平方」",
          html: () => `x<sup>2</sup>${formatTerm(b, "x")} + ${inputHTML(1, 0)} = ${rhs1} + ${inputHTML(1, 1)}`,
          answers: [String(sq), String(sq)],
          hint: `${b} 的一半是 ${b / 2}，平方為 ${sq}。`,
          solText: `兩邊同加 ${sq}`
        },
        {
          title: "步驟 3：化為完全平方式",
          html: () => `(x ${innerSign} ${inputHTML(2, 0)})<sup>2</sup> = ${inputHTML(2, 1)}`,
          answers: [String(absH), String(k)],
          hint: `左邊為 (x ${innerSign} ${absH})²，右邊為 ${rhs1} + ${sq} = ${k}。`,
          solText: `(x ${innerSign} ${absH})² = ${k}`
        },
        {
          title: "步驟 4：兩邊開根號並移項求解",
          html: () => `x = ${inputHTML(3, 0)} ± ${sqrtHTML(inputHTML(3, 1))}`,
          answers: [String(h), String(k)],
          hint: `移項後得 x = ${h} ± √${k}。`,
          solText: `x = ${h} ± √${k}`
        }
      ]
    };
  }

  // ③ 首項係數不為 1（可整除）：a(x - h)^2 = a*k
  if (chosenType === "eq_a") {
    const a = randChoice([2, 3, 4, 5]);
    const h = randChoice([-4, -3, -2, -1, 1, 2, 3, 4]);
    const k = randChoice([2, 3, 5, 6, 7]);
    const bNorm = -2 * h;
    const cNorm = h * h - k;
    const b = a * bNorm;
    const c = a * cNorm;
    const rhs1 = -cNorm;
    const sq = h * h;
    const innerSign = h > 0 ? "-" : "+";
    const absH = Math.abs(h);

    return {
      badge: "🎲 無限出題｜③ 首項係數不為 1",
      desc: "請利用配方法求解下列一元二次方程式：",
      prompt: `${a}x<sup>2</sup>${formatTerm(b, "x")}${formatTerm(c)} = 0`,
      steps: [
        {
          title: `步驟 1：移常數項，並兩邊同除以首項係數 ${a}`,
          html: () => `x<sup>2</sup> ${bNorm > 0 ? "+" : "-"} ${inputHTML(0, 0)}x = ${inputHTML(0, 1)}`,
          answers: [String(Math.abs(bNorm)), String(rhs1)],
          hint: `先移項得 ${a}x²${formatTerm(b, "x")} = ${-c}，再同除以 ${a}。`,
          solText: `x²${formatTerm(bNorm, "x")} = ${rhs1}`
        },
        {
          title: "步驟 2：兩邊同加「一次項係數一半的平方」",
          html: () => `x<sup>2</sup>${formatTerm(bNorm, "x")} + ${inputHTML(1, 0)} = ${rhs1} + ${inputHTML(1, 1)}`,
          answers: [String(sq), String(sq)],
          hint: `${bNorm} 的一半是 ${bNorm / 2}，平方為 ${sq}。`,
          solText: `兩邊同加 ${sq}`
        },
        {
          title: "步驟 3：化為完全平方式",
          html: () => `(x ${innerSign} ${inputHTML(2, 0)})<sup>2</sup> = ${inputHTML(2, 1)}`,
          answers: [String(absH), String(k)],
          hint: `左邊為 (x ${innerSign} ${absH})²，右邊為 ${rhs1} + ${sq} = ${k}。`,
          solText: `(x ${innerSign} ${absH})² = ${k}`
        },
        {
          title: "步驟 4：兩邊開根號並移項求解",
          html: () => `x = ${inputHTML(3, 0)} ± ${sqrtHTML(inputHTML(3, 1))}`,
          answers: [String(h), String(k)],
          hint: `移項後得到 x = ${h} ± √${k}。`,
          solText: `x = ${h} ± √${k}`
        }
      ]
    };
  }

  // ④ 分數係數挑戰：a x^2 + b x + c = 0 (a=2, b 為奇數, 有理根)
  if (chosenType === "eq_frac") {
    const a = 2;
    const p = randChoice([-5, -3, -1, 1, 3, 5]); // half = p / 4
    const q = randChoice([1, 3, 5, 7]); // sqrt(rhs) = q / 4, 且 p 與 q 同奇偶保證整數或半整數根
    // 2(x + p/4)^2 = 2*(q^2/16) => 2x^2 + p*x + (p^2 - q^2)/8 = 0
    // 確保 (p^2 - q^2) 是 8 的倍數（兩奇數平方差必為 8 的倍數！）
    const c = (p * p - q * q) / 8;
    const rhs1Num = -c;
    const [bNum, bDen] = simplifyFrac(p, 2);
    const [rhs1FNum, rhs1FDen] = simplifyFrac(rhs1Num, 2);
    const rhs1Str = rhs1FDen === 1 ? `${rhs1FNum}` : `${rhs1FNum}/${rhs1FDen}`;
    const halfNum = Math.abs(p);
    const sqNum = p * p;
    const rhs2Num = q * q;
    const signHalf = p > 0 ? "+" : "-";

    const [r1N, r1D] = simplifyFrac(-p + q, 4);
    const [r2N, r2D] = simplifyFrac(-p - q, 4);
    const r1Str = r1D === 1 ? `${r1N}` : `${r1N}/${r1D}`;
    const r2Str = r2D === 1 ? `${r2N}` : `${r2N}/${r2D}`;

    return {
      badge: "🎲 無限出題｜④ 分數係數挑戰",
      desc: "請利用配方法求解下列一元二次方程式（空格可直接輸入分數如 3/2）：",
      prompt: `2x<sup>2</sup>${formatTerm(p, "x")}${formatTerm(c)} = 0`,
      steps: [
        {
          title: "步驟 1：移常數項並同除以首項係數 2",
          html: () => `x<sup>2</sup> ${p > 0 ? "+" : "-"} ${inputHTML(0, 0, "分數")}x = ${inputHTML(0, 1)}`,
          answers: [`${Math.abs(bNum)}/${bDen}`, rhs1Str],
          hint: `移項得 2x²${formatTerm(p, "x")} = ${-c}，再同除以 2。`,
          solText: `x² + (${bNum}/${bDen})x = ${rhs1Str}`
        },
        {
          title: "步驟 2：兩邊配方（加一次項係數一半的平方）",
          html: () => `x<sup>2</sup>${formatTerm(p, "x").replace(p + "x", fracHTML(p, 2) + "x")} + ${inputHTML(1, 0, "分數")} = ${rhs1Str} + ${inputHTML(1, 1, "分數")}`,
          answers: [`${sqNum}/16`, `${sqNum}/16`],
          hint: `一次項係數的一半為 ${p}/4，平方為 (${p}/4)² = ${sqNum}/16。`,
          solText: `兩邊同加 ${sqNum}/16`
        },
        {
          title: "步驟 3：化為完全平方式並通分合併",
          html: () => `(x ${signHalf} ${inputHTML(2, 0, "分數")})<sup>2</sup> = ${inputHTML(2, 1, "分數")}`,
          answers: [`${halfNum}/4`, `${rhs2Num}/16`],
          hint: `左邊為 (x ${signHalf} ${halfNum}/4)²，右邊通分合併為 ${rhs2Num}/16。`,
          solText: `(x ${signHalf} ${halfNum}/4)² = ${rhs2Num}/16`
        },
        {
          title: "步驟 4：開根號並移項求出兩根（順序可互換）",
          html: () => `x ${signHalf} ${fracHTML(halfNum, 4)} = ±${fracHTML(q, 4)} &nbsp;⇒&nbsp; x = ${inputHTML(3, 0)} 或 ${inputHTML(3, 1)}`,
          answers: [r1Str, r2Str],
          unordered: true,
          hint: `x = ${-p}/4 ± ${q}/4，化簡後得到 ${r1Str} 與 ${r2Str}。`,
          solText: `x = ${r1Str} 或 ${r2Str}`
        }
      ]
    };
  }

  // ⑤ 二次函數頂點式（首項係數為 1）：y = (x - h)^2 + k
  if (chosenType === "fn_pos") {
    const h = randChoice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]);
    const k = randChoice([-8, -5, -3, -2, 1, 2, 3, 4, 6, 8]);
    const b = -2 * h;
    const c = h * h + k;
    const sq = h * h;
    const innerSign = h > 0 ? "-" : "+";
    const absH = Math.abs(h);

    return {
      badge: "🎲 無限出題｜⑤ 二次函數頂點式（基礎）",
      desc: "請將二次函數化為頂點式，並判讀頂點座標與對稱軸：",
      prompt: `y = x<sup>2</sup>${formatTerm(b, "x")}${formatTerm(c)}`,
      steps: [
        {
          title: "步驟 1：括號內配方，括號外減去等量數值維持平衡",
          html: () => `y = (x<sup>2</sup>${formatTerm(b, "x")} + ${inputHTML(0, 0)})${formatTerm(c)} - ${inputHTML(0, 1)}`,
          answers: [String(sq), String(sq)],
          hint: `${b} 的一半是 ${b / 2}，平方為 ${sq}。括號內加 ${sq}，外面減 ${sq}。`,
          solText: `括號內加 ${sq}，外面減 ${sq}`
        },
        {
          title: "步驟 2：整理成二次函數頂點式",
          html: () => `y = (x ${innerSign} ${inputHTML(1, 0)})<sup>2</sup> + ${inputHTML(1, 1)}`,
          answers: [String(absH), String(k)],
          hint: `y = (x ${innerSign} ${absH})² + (${c} - ${sq}) = (x ${innerSign} ${absH})² + (${k})。`,
          solText: `y = (x ${innerSign} ${absH})² + (${k})`
        },
        {
          title: "步驟 3：判讀頂點座標與對稱軸（注意 x 座標正負號）",
          html: () => `頂點座標：( ${inputHTML(2, 0)} , ${inputHTML(2, 1)} ) ，對稱軸：x = ${inputHTML(2, 2)}`,
          answers: [String(h), String(k), String(h)],
          hint: `令括號 x ${innerSign} ${absH} = 0 得頂點 x = ${h}，頂點 y = ${k}。`,
          solText: `頂點 (${h}, ${k})，對稱軸 x = ${h}`
        }
      ]
    };
  }

  // ⑥ 二次函數頂點式（首項係數為負數）：y = a(x - h)^2 + k (a < 0)
  const a = randChoice([-3, -2]);
  const h = randChoice([-4, -3, -2, -1, 1, 2, 3, 4]);
  const k = randChoice([-6, -4, -2, 1, 3, 5, 7]);
  const bNorm = -2 * h;
  const b = a * bNorm;
  const c = a * h * h + k;
  const sq = h * h;
  const addBack = -a * sq;
  const innerSign = h > 0 ? "-" : "+";
  const absH = Math.abs(h);

  return {
    badge: "🎲 無限出題｜⑥ 二次函數頂點式（負係數）",
    desc: "請將二次函數化為頂點式，並判讀頂點座標與對稱軸：",
    prompt: `y = ${a}x<sup>2</sup>${formatTerm(b, "x")}${formatTerm(c)}`,
    steps: [
      {
        title: `步驟 1：前兩項提出首項係數 ${a}（注意括號內要變號！）`,
        html: () => `y = ${a}(x<sup>2</sup> ${bNorm > 0 ? "+" : "-"} ${inputHTML(0, 0)}x)${formatTerm(c)}`,
        answers: [String(Math.abs(bNorm))],
        hint: `${b}x 提出 ${a} 後，括號內一次項係數變為 ${bNorm}。`,
        solText: `y = ${a}(x²${formatTerm(bNorm, "x")})${formatTerm(c)}`
      },
      {
        title: `步驟 2：括號內配方，外面平衡（小心乘上係數 ${a}）`,
        html: () => `y = ${a}(x<sup>2</sup>${formatTerm(bNorm, "x")} + ${inputHTML(1, 0)})${formatTerm(c)} + ${inputHTML(1, 1)}`,
        answers: [String(sq), String(addBack)],
        hint: `括號內加 ${sq}，乘上外面的 ${a} 其實減了 ${addBack}，所以後面要加回 ${addBack}！`,
        solText: `括號內加 ${sq}，外面加回 ${addBack}`
      },
      {
        title: "步驟 3：整理成二次函數頂點式",
        html: () => `y = ${a}(x ${innerSign} ${inputHTML(2, 0)})<sup>2</sup> + ${inputHTML(2, 1)}`,
        answers: [String(absH), String(k)],
        hint: `常數項計算：${c} + ${addBack} = ${k}。`,
        solText: `y = ${a}(x ${innerSign} ${absH})² + (${k})`
      },
      {
        title: "步驟 4：判讀頂點座標與對稱軸（注意 x 座標正負號！）",
        html: () => `頂點座標：( ${inputHTML(3, 0)} , ${inputHTML(3, 1)} ) ，對稱軸：x = ${inputHTML(3, 2)}`,
        answers: [String(h), String(k), String(h)],
        hint: `令 x ${innerSign} ${absH} = 0 得頂點 x = ${h}，頂點 y = ${k}。`,
        solText: `頂點 (${h}, ${k})，對稱軸 x = ${h}`
      }
    ]
  };
}

// 狀態管理
let currentMode = "infinite"; // 'infinite' | 'classic'
let selectedType = "all";
let classicIdx = 0;
let currentQuestion = null;
let unlockedStep = 0;
let solvedCount = 0;
let streakCount = 0;
let currentSolved = false;

function switchMode(mode) {
  currentMode = mode;
  document.getElementById("modeInfiniteBtn").classList.toggle("active", mode === "infinite");
  document.getElementById("modeClassicBtn").classList.toggle("active", mode === "classic");
  document.getElementById("infiniteControls").style.display = mode === "infinite" ? "block" : "none";
  document.getElementById("classicControls").style.display = mode === "classic" ? "block" : "none";

  if (mode === "infinite") {
    generateNewInfiniteQuestion();
  } else {
    loadClassic(classicIdx, document.querySelectorAll("#classicChips .chip")[classicIdx]);
  }
}

function selectType(type, el) {
  selectedType = type;
  document.querySelectorAll("#infiniteControls .chip").forEach(c => c.classList.remove("active"));
  if (el) el.classList.add("active");
  generateNewInfiniteQuestion();
}

function generateNewInfiniteQuestion() {
  currentQuestion = createDynamicQuestion(selectedType);
  renderQuestion();
}

function loadClassic(idx, el) {
  classicIdx = idx;
  document.querySelectorAll("#classicChips .chip").forEach(c => c.classList.remove("active"));
  if (el) el.classList.add("active");
  currentQuestion = CLASSIC_QUESTIONS[idx];
  renderQuestion();
}

function toggleCheat() {
  document.getElementById("cheatSheet").classList.toggle("open");
}

function renderQuestion() {
  unlockedStep = 0;
  currentSolved = false;
  document.getElementById("qBadge").innerText = currentQuestion.badge;
  document.getElementById("qDesc").innerText = currentQuestion.desc;
  document.getElementById("qPrompt").innerHTML = currentQuestion.prompt;
  document.getElementById("completeBanner").classList.remove("show");

  const container = document.getElementById("stepsContainer");
  container.innerHTML = "";

  currentQuestion.steps.forEach((step, idx) => {
    const card = document.createElement("div");
    card.className = `step-card ${idx === 0 ? "active" : "locked"}`;
    card.id = `stepCard_${idx}`;
    card.innerHTML = `
      <div class="step-header">
        <div class="step-title" id="stepTitle_${idx}">${idx === 0 ? "✏️" : "🔒"} ${step.title}</div>
      </div>
      <div class="equation-line">${step.html()}</div>
      <div class="step-actions">
        <button class="btn-check" onclick="checkStep(${idx})">✔️ 檢查這一步</button>
        <button class="btn-hint" onclick="showHint(${idx})">💡 提示</button>
        <button class="btn-sol" onclick="showSol(${idx})">👀 看這步解答</button>
      </div>
      <div class="feedback-box" id="fb_${idx}"></div>
    `;
    container.appendChild(card);
  });

  setTimeout(() => {
    const firstInput = document.getElementById("inp_0_0");
    if (firstInput) firstInput.focus();
  }, 50);
}

function checkStep(stepIdx) {
  const step = currentQuestion.steps[stepIdx];
  const fb = document.getElementById(`fb_${stepIdx}`);
  const userVals = [];
  const inputs = [];

  for (let i = 0; i < step.answers.length; i++) {
    const inp = document.getElementById(`inp_${stepIdx}_${i}`);
    inputs.push(inp);
    userVals.push(inp.value);
  }

  if (userVals.some(v => v.trim() === "")) {
    fb.className = "feedback-box hint";
    fb.innerText = "⚠️ 請先將這一步的所有空格填寫完整喔！";
    return;
  }

  let isCorrect = false;
  if (step.unordered && step.answers.length === 2) {
    const u0 = parseVal(userVals[0]), u1 = parseVal(userVals[1]);
    const a0 = parseVal(step.answers[0]), a1 = parseVal(step.answers[1]);
    isCorrect = (isClose(u0, a0) && isClose(u1, a1)) || (isClose(u0, a1) && isClose(u1, a0));
    inputs.forEach(inp => {
      inp.classList.remove("correct", "wrong");
      inp.classList.add(isCorrect ? "correct" : "wrong");
    });
  } else {
    isCorrect = true;
    for (let i = 0; i < step.answers.length; i++) {
      const u = parseVal(userVals[i]);
      const a = parseVal(step.answers[i]);
      const ok = isClose(u, a);
      inputs[i].classList.remove("correct", "wrong");
      inputs[i].classList.add(ok ? "correct" : "wrong");
      if (!ok) isCorrect = false;
    }
  }

  if (isCorrect) {
    fb.className = "feedback-box ok";
    fb.innerText = "🎉 太棒了！這一步完全正確！";
    const card = document.getElementById(`stepCard_${stepIdx}`);
    card.classList.remove("active");
    card.classList.add("done");
    document.getElementById(`stepTitle_${stepIdx}`).innerText = `✅ ${step.title}`;

    if (stepIdx + 1 < currentQuestion.steps.length) {
      unlockedStep = Math.max(unlockedStep, stepIdx + 1);
      const nextCard = document.getElementById(`stepCard_${stepIdx + 1}`);
      nextCard.classList.remove("locked");
      nextCard.classList.add("active");
      document.getElementById(`stepTitle_${stepIdx + 1}`).innerText = `✏️ ${currentQuestion.steps[stepIdx + 1].title}`;
      const nextInp = document.getElementById(`inp_${stepIdx + 1}_0`);
      if (nextInp) nextInp.focus();
    } else if (!currentSolved) {
      currentSolved = true;
      solvedCount++;
      streakCount++;
      document.getElementById("solvedCount").innerText = solvedCount;
      document.getElementById("streakCount").innerText = streakCount;

      const banner = document.getElementById("completeBanner");
      const nextBtn = document.getElementById("nextActionBtn");
      if (currentMode === "infinite") {
        nextBtn.innerText = "✨ 再出一題新題目（無限練習）";
      } else {
        nextBtn.innerText = classicIdx + 1 < CLASSIC_QUESTIONS.length ? "➡️ 前往下一道經典題" : "🎲 切換到無限隨機出題模式";
      }
      banner.classList.add("show");
    }
  } else {
    streakCount = 0;
    document.getElementById("streakCount").innerText = streakCount;
    fb.className = "feedback-box err";
    fb.innerText = `❌ 還差一點點喔！小提醒：${step.hint}`;
  }
}

function showHint(stepIdx) {
  const fb = document.getElementById(`fb_${stepIdx}`);
  fb.className = "feedback-box hint";
  fb.innerText = `💡 提示：${currentQuestion.steps[stepIdx].hint}`;
}

function showSol(stepIdx) {
  const fb = document.getElementById(`fb_${stepIdx}`);
  fb.className = "feedback-box hint";
  fb.innerText = `👀 參考解答：${currentQuestion.steps[stepIdx].solText}`;
}

function handleNextAction() {
  if (currentMode === "infinite") {
    generateNewInfiniteQuestion();
  } else if (classicIdx + 1 < CLASSIC_QUESTIONS.length) {
    loadClassic(classicIdx + 1, document.querySelectorAll("#classicChips .chip")[classicIdx + 1]);
  } else {
    switchMode("infinite");
  }
  window.scrollTo({ top: 0, behavior: "smooth" });
}

// 預設啟動無限隨機出題
generateNewInfiniteQuestion();
</script>
</body>
</html>
"""

components.html(HTML_APP, height=1150, scrolling=True)
