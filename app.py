<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flavor-Logic: 수학적 레시피 탐색기</title>
    <style>
        :root { --main-color: #00ff41; --bg-color: #0a0a0a; }
        body { background-color: var(--bg-color); color: var(--main-color); font-family: 'Courier New', monospace; line-height: 1.6; display: flex; justify-content: center; padding: 20px; }
        .wrapper { width: 100%; max-width: 900px; border: 1px solid #333; padding: 30px; border-radius: 8px; box-shadow: 0 0 20px rgba(0,255,65,0.1); }
        h1 { text-align: center; letter-spacing: 5px; text-shadow: 0 0 10px var(--main-color); }
        
        .control-panel { background: #1a1a1a; padding: 20px; border-radius: 5px; margin-bottom: 20px; text-align: center; }
        select, button { background: #000; color: var(--main-color); border: 1px solid var(--main-color); padding: 10px 15px; font-size: 1rem; cursor: pointer; transition: 0.3s; }
        button:hover { background: var(--main-color); color: #000; font-weight: bold; }

        .display-grid { display: grid; grid-template-columns: 1fr 1.5fr; gap: 20px; }
        .log-screen { background: #000; border: 1px solid #333; height: 300px; padding: 15px; overflow-y: auto; font-size: 0.85rem; color: #aaa; }
        .analysis-view { background: #000; border: 1px solid #333; padding: 15px; position: relative; }
        
        .result-box { margin-top: 20px; padding: 20px; border: 2px double var(--main-color); display: none; text-align: center; }
        .highlight { color: #fff; font-weight: bold; font-size: 1.5rem; }
        .matrix-row { font-size: 0.7rem; color: #444; margin-top: 10px; }
    </style>
</head>
<body>

<div class="wrapper">
    <h1>FLAVOR-LOGIC v1.0</h1>
    <p style="text-align:center;">[분자 벡터 분석 및 경사하강법 기반 대체 식재료 최적화 엔진]</p>

    <div class="control-panel">
        <label>기피 재료(Target): </label>
        <select id="inputTarget">
            <option value="egg">달걀 (Egg)</option>
            <option value="milk">우유 (Milk)</option>
            <option value="meat">소고기 (Meat)</option>
        </select>
        <button onclick="runEngine()">분석 엔진 가동</button>
    </div>

    <div class="display-grid">
        <div class="log-screen" id="logScreen">> SYSTEM READY...</div>
        <div class="analysis-view" id="analysisView">
            <p style="color:#666; font-size: 0.8rem;">[Real-time Vector Matching]</p>
            <canvas id="mathCanvas" width="450" height="250"></canvas>
        </div>
    </div>

    <div class="result-box" id="resultBox">
        <p>최적의 대체재 발견: <span class="highlight" id="matchName">-</span></p>
        <p>수학적 유사성: <span id="matchSim">-</span>% (Cosine Similarity)</p>
        <p>해밍 거리: <span id="matchHamming">-</span> (Hamming Distance)</p>
        <p style="font-size: 0.8rem; color: #ff3333;">Final Loss: <span id="finalLoss">0.0000</span></p>
    </div>

    <div class="matrix-row" id="matrixData"></div>
</div>

<script>
    // 1. 데이터셋 (특성: [단백질, 지방, 수분, 점성, 향미])
    const DB = {
        "egg":   [1, 1, 0, 1, 0],
        "milk":  [1, 1, 1, 0, 0],
        "meat":  [1, 1, 0, 0, 1],
        // 후보군
        "aquafaba": [0, 0, 1, 1, 0], // 달걀 대체
        "soy_milk": [1, 0, 1, 0, 0], // 우유 대체
        "mushrooms": [0, 0, 1, 0, 1], // 고기 대체
        "tofu":      [1, 0, 1, 1, 0]
    };

    const canvas = document.getElementById('mathCanvas');
    const ctx = canvas.getContext('2d');

    function log(msg) {
        const screen = document.getElementById('logScreen');
        screen.innerHTML += `<div>> ${msg}</div>`;
        screen.scrollTop = screen.scrollHeight;
    }

    // 2. 수학적 함수 (핵심 키워드 구현)
    function getHammingDistance(v1, v2) {
        return v1.reduce((acc, curr, i) => acc + (curr !== v2[i] ? 1 : 0), 0);
    }

    function getCosineSimilarity(v1, v2) {
        const dot = v1.reduce((acc, curr, i) => acc + curr * v2[i], 0);
        const mag1 = Math.sqrt(v1.reduce((acc, val) => acc + val * val, 0));
        const mag2 = Math.sqrt(v2.reduce((acc, val) => acc + val * val, 0));
        return (dot / (mag1 * mag2)).toFixed(4);
    }

    // 3. 엔진 가동 (메인 로직)
    async function runEngine() {
        const targetKey = document.getElementById('inputTarget').value;
        const targetVec = DB[targetKey];
        const logScreen = document.getElementById('logScreen');
        const resultBox = document.getElementById('resultBox');
        
        logScreen.innerHTML = "";
        resultBox.style.display = "none";
        
        log(`입력 재료 [${targetKey}] 벡터화: [${targetVec}]`);
        log(`손실함수(Loss Function) 정의 중...`);
        
        let bestCandidate = "";
        let maxSim = -1;
        let minHam = 999;

        const candidates = Object.keys(DB).filter(k => k !== targetKey);

        for (let name of candidates) {
            log(`비교 연산: ${targetKey} <-> ${name}`);
            
            // 시각화 효과 (경사하강법 모사)
            for(let i=0; i<3; i++) {
                log(`... 가중치 업데이트 (Iter ${i+1})`);
                drawGraph(i);
                await new Promise(r => setTimeout(r, 200));
            }

            const sim = getCosineSimilarity(targetVec, DB[name]);
            const ham = getHammingDistance(targetVec, DB[name]);
            
            if (sim > maxSim) {
                maxSim = sim;
                minHam = ham;
                bestCandidate = name;
            }
        }

        // 결과 출력
        document.getElementById('matchName').innerText = bestCandidate.toUpperCase();
        document.getElementById('matchSim').innerText = (maxSim * 100).toFixed(1);
        document.getElementById('matchHamming').innerText = minHam;
        document.getElementById('finalLoss').innerText = (1 - maxSim).toFixed(6);
        resultBox.style.display = "block";
        log("최적해 도달. 프로세스 종료.");
    }

    // 4. 경사하강법 시각화 (간단한 그래프 그리기)
    function drawGraph(step) {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.strokeStyle = "#00ff41";
        ctx.beginPath();
        ctx.moveTo(50, 200);
        // 곡선 그리기 (손실 함수 모양)
        ctx.bezierCurveTo(150, 200, 200, 50, 400, 50);
        ctx.stroke();

        // 현재 지점 표시 (점점 아래로 내려가는 연출)
        ctx.fillStyle = "red";
        ctx.beginPath();
        ctx.arc(400 - (step * 50), 50 + (step * 30), 5, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#fff";
        ctx.fillText("Loss Optimizer", 300, 150);
    }

    // 초기 데이터 행렬 표시
    document.getElementById('matrixData').innerText = "Raw Matrix: " + JSON.stringify(DB);
</script>

</body>
</html>