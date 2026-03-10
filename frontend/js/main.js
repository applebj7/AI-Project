let currentLevel = '초등';

// 탭 전환 로직
document.querySelectorAll('.level-tab').forEach(tab => {
    tab.addEventListener('click', () => {
        document.querySelector('.level-tab.active').classList.remove('active');
        tab.classList.add('active');
        currentLevel = tab.dataset.level;
    });
});

document.getElementById('calc-btn').addEventListener('click', async () => {
    const expression = document.getElementById('expression-input').value;
    const btn = document.getElementById('calc-btn');
    
    if (!expression) {
        alert('수식을 입력해 주세요!');
        return;
    }

    // 로딩 상태 표시
    btn.disabled = true;
    btn.innerText = '계산 중...';

    try {
        const response = await fetch('http://localhost:5000/api/calculate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ expression, level: currentLevel })
        });
        
        const data = await response.json();
        renderResult(data);
        fetchHistory(); // 이력 업데이트
    } catch (error) {
        console.error('Error:', error);
        alert('서버 연결에 실패했습니다. (서버가 실행 중인지 확인해 주세요)');
    } finally {
        btn.disabled = false;
        btn.innerText = '계산하기';
    }
});

function renderResult(data) {
    const container = document.getElementById('result-container');
    container.classList.remove('hidden');
    
    container.innerHTML = `
        <div class="result-card">
            <h2>${data.result}</h2>
            
            <div class="concept-box">
                <strong style="display: block; margin-bottom: 0.5rem; color: var(--primary);">💡 핵심 개념</strong>
                <p>${data.concept}</p>
            </div>

            <div style="margin-bottom: 2rem;">
                <h3 style="margin-bottom: 1.5rem; font-family: Outfit;">📝 단계별 풀이</h3>
                <ul class="steps-list">
                    ${data.steps.map(step => `<li>${step}</li>`).join('')}
                </ul>
            </div>

            <div style="background: #F8FAFC; padding: 1.5rem; border-radius: 20px;">
                <h3 style="margin-bottom: 1rem; font-size: 1rem; color: var(--text-muted);">🎯 유사 문제로 더 알아보기</h3>
                <div style="display: flex; flex-direction: column; gap: 0.8rem;">
                    ${data.similar_problems.map(p => `
                        <div style="background: white; padding: 1rem; border-radius: 12px; border: 1px solid #E2E8F0;">
                            ${p}
                        </div>
                    `).join('')}
                </div>
            </div>
        </div>
    `;
    
    // 부드럽게 스크롤 이동
    container.scrollIntoView({ behavior: 'smooth' });

    // KaTeX 수식 렌더링 실행
    if (window.renderMathInElement) {
        renderMathInElement(container, {
            delimiters: [
                {left: '$$', right: '$$', display: true},
                {left: '$', right: '$', display: false}
            ],
            throwOnError : false
        });
    }
}

async function fetchHistory() {
    try {
        const response = await fetch('http://localhost:5000/api/history');
        const data = await response.json();
        
        const historyList = document.getElementById('history-list');
        historyList.innerHTML = data.map(h => `
            <div class="history-item">
                <div class="h-exp">${h.expression}</div>
                <div class="h-res">${h.result}</div>
                <div class="h-meta">
                    <span>${h.level}</span>
                    <span>${h.created_at}</span>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('History Error:', error);
    }
}

// 초기 로드 시 이력 가져오기
fetchHistory();
