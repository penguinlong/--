// ===== 全局状态 =====
let currentRecord = null;
let currentYear = new Date().getFullYear();

// ===== 初始化 =====
document.addEventListener('DOMContentLoaded', async function() {
    initEventListeners();
    await loadRecordFromUrl();
});

// ===== 初始化事件监听 =====
function initEventListeners() {
    // 时间线控制
    document.getElementById('prev-year').addEventListener('click', () => changeYear(-1));
    document.getElementById('next-year').addEventListener('click', () => changeYear(1));
    
    // 分析标签页切换
    document.querySelectorAll('.analysis-tab').forEach(tab => {
        tab.addEventListener('click', function() {
            const tabId = this.getAttribute('data-tab');
            switchAnalysisTab(tabId);
        });
    });
    
    // 底部操作按钮
    document.getElementById('back-btn').addEventListener('click', () => {
        window.history.back();
    });
    
    document.getElementById('copy-btn').addEventListener('click', copyResult);
    document.getElementById('note-btn').addEventListener('click', addNote);
}

// ===== 从URL加载记录 =====
async function loadRecordFromUrl() {
    try {
        const urlParams = new URLSearchParams(window.location.search);
        const recordId = urlParams.get('recordId');
        
        if (!recordId) {
            console.error('未提供记录ID');
            return;
        }
        
        // 确保数据库已初始化
        if (!db.db) await db.init();
        
        // 从数据库获取记录
        const record = await db.getRecord(parseInt(recordId));
        
        if (!record) {
            console.error('未找到记录:', recordId);
            alert('未找到记录，将显示默认信息。');
            return;
        }
        
        if (!record.fullData) {
            console.error('记录没有完整数据');
            alert('该记录没有完整的排盘数据，将显示基本信息。');
            return;
        }
        
        currentRecord = record;
        displayRecordData(record);
        
    } catch (error) {
        console.error('加载记录失败:', error);
        alert('加载记录失败，请重试。');
    }
}

// ===== 显示记录数据 =====
function displayRecordData(record) {
    const data = record.fullData;
    
    // 显示基本信息
    document.getElementById('info-name').textContent = record.name || '匿名';
    document.getElementById('info-solar').textContent = data.solar_date || '';
    document.getElementById('info-lunar').textContent = data.lunar_date || '';
    
    // 显示四柱
    const baziText = `${data.year || ''} ${data.month || ''} ${data.day || ''} ${data.hour || ''}`;
    document.getElementById('info-bazi').textContent = baziText;
    
    // 显示排盘表格
    displayPaiPanTable(data);
    
    // 显示详细分析
    displayAnalysis(data);
    
    // 显示三垣
    displaySanyuan(data);
    
    // 显示年纳音坐支长生
    displayNayinChangsheng(data);
    
    // 初始化时间线
    initTimeline(data);
}

// ===== 显示排盘表格 =====
function displayPaiPanTable(data) {
    // 显示十神
    displayTenGods(data);
    
    // 显示天干地支
    displayHeavenlyStemAndEarthlyBranch(data);
    
    // 显示纳音
    displayNayinRow(data);
    
    // 显示五行强弱
    displayWuxingRow(data);
    
    // 显示长生
    displayChangshengRow(data);
    
    // 显示神煞
    displayShenShaRow(data);
}

// 显示十神
function displayTenGods(data) {
    const tenGods = data.ten_gods || {};
    
    const elements = {
        'ten-god-year': tenGods.year_gan || '',
        'ten-god-month': tenGods.month_gan || '',
        'ten-god-day': tenGods.day_gan || '',
        'ten-god-hour': tenGods.hour_gan || '',
        'ten-god-taiyuan': '胎',
        'ten-god-minggong': '命',
        'ten-god-shengong': '身'
    };
    
    Object.entries(elements).forEach(([id, text]) => {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = text;
        }
    });
}

// 显示天干地支
function displayHeavenlyStemAndEarthlyBranch(data) {
    // 年柱
    if (data.year) {
        setStemBranch('year', data.year);
    }
    
    // 月柱
    if (data.month) {
        setStemBranch('month', data.month);
    }
    
    // 日柱
    if (data.day) {
        setStemBranch('day', data.day);
    }
    
    // 时柱
    if (data.hour) {
        setStemBranch('hour', data.hour);
    }
    
    // 胎元
    if (data.taiyuan && data.taiyuan.ganzhi) {
        setStemBranch('taiyuan', data.taiyuan.ganzhi);
    }
    
    // 命宫
    if (data.minggong && data.minggong.ganzhi) {
        setStemBranch('minggong', data.minggong.ganzhi);
    }
    
    // 身宫
    if (data.shengong && data.shengong.ganzhi) {
        setStemBranch('shengong', data.shengong.ganzhi);
    }
}

function setStemBranch(type, ganzhi) {
    const stem = document.getElementById(`stem-${type}`);
    const branch = document.getElementById(`branch-${type}`);
    
    if (stem && branch && ganzhi.length >= 2) {
        const gan = ganzhi.charAt(0);
        const zhi = ganzhi.charAt(1);
        
        stem.textContent = gan;
        branch.textContent = zhi;
        
        stem.className = `table-cell stem-cell ${getWuxingClass(gan)}`;
        branch.className = `table-cell branch-cell ${getWuxingClass(zhi)}`;
    }
}

function getWuxingClass(zhi) {
    const wuxingMap = {
        '甲': 'wood', '乙': 'wood',
        '丙': 'fire', '丁': 'fire',
        '戊': 'earth', '己': 'earth',
        '庚': 'metal', '辛': 'metal',
        '壬': 'water', '癸': 'water',
        '寅': 'wood', '卯': 'wood',
        '巳': 'fire', '午': 'fire',
        '辰': 'earth', '戌': 'earth', '丑': 'earth', '未': 'earth',
        '申': 'metal', '酉': 'metal',
        '亥': 'water', '子': 'water'
    };
    
    return wuxingMap[zhi] || '';
}

// 显示纳音行
function displayNayinRow(data) {
    const elements = {
        'nayin-year': data.year_nayin || '',
        'nayin-month': data.month_nayin || '',
        'nayin-day': data.day_nayin || '',
        'nayin-hour': data.hour_nayin || '',
        'nayin-taiyuan': (data.taiyuan && data.taiyuan.nayin) || '',
        'nayin-minggong': (data.minggong && data.minggong.nayin) || '',
        'nayin-shengong': (data.shengong && data.shengong.nayin) || ''
    };
    
    Object.entries(elements).forEach(([id, text]) => {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = text;
        }
    });
}

// 显示五行强弱行
function displayWuxingRow(data) {
    // 这里需要实现五行强弱计算逻辑
    // 暂时显示预留信息
    const types = ['year', 'month', 'day', 'hour', 'taiyuan', 'minggong', 'shengong'];
    types.forEach(type => {
        const element = document.getElementById(`wuxing-${type}`);
        if (element) {
            element.textContent = '待计算';
            element.className = 'table-cell wuxing-cell';
        }
    });
}

// 显示长生行
function displayChangshengRow(data) {
    const types = ['year', 'month', 'day', 'hour', 'taiyuan', 'minggong', 'shengong'];
    const changshengData = data.nayin_changsheng || {};
    
    types.forEach(type => {
        const element = document.getElementById(`changsheng-${type}`);
        if (element) {
            let text = '';
            let className = 'table-cell changsheng-cell';
            
            if (type === 'taiyuan' && data.taiyuan && data.taiyuan.changsheng) {
                text = `${data.taiyuan.changsheng.position || ''} (${data.taiyuan.changsheng.ji_xiong || ''})`;
                className += ` ${getJiXiongClass(data.taiyuan.changsheng.ji_xiong)}`;
            } else if (type === 'minggong' && data.minggong && data.minggong.changsheng) {
                text = `${data.minggong.changsheng.position || ''} (${data.minggong.changsheng.ji_xiong || ''})`;
                className += ` ${getJiXiongClass(data.minggong.changsheng.ji_xiong)}`;
            } else if (type === 'shengong' && data.shengong && data.shengong.changsheng) {
                text = `${data.shengong.changsheng.position || ''} (${data.shengong.changsheng.ji_xiong || ''})`;
                className += ` ${getJiXiongClass(data.shengong.changsheng.ji_xiong)}`;
            } else if (changshengData[type]) {
                text = `${changshengData[type].position || ''} (${changshengData[type].ji_xiong || ''})`;
                className += ` ${getJiXiongClass(changshengData[type].ji_xiong)}`;
            } else {
                text = '待计算';
            }
            
            element.textContent = text;
            element.className = className;
        }
    });
}

function getJiXiongClass(jiXiong) {
    switch (jiXiong) {
        case '吉': return 'ji';
        case '平': return 'ping';
        case '凶': return 'xiong';
        default: return '';
    }
}

// 显示神煞行
function displayShenShaRow(data) {
    // 神煞算法待实现，先显示预留信息
    const types = ['year', 'month', 'day', 'hour', 'taiyuan', 'minggong', 'shengong'];
    types.forEach(type => {
        const element = document.getElementById(`shen-sha-${type}`);
        if (element) {
            element.textContent = '神煞待计算';
        }
    });
}

// ===== 显示详细分析 =====
function displayAnalysis(data) {
    displayWuxingAnalysis(data);
    displayShenshaAnalysis(data);
    displayChangshengAnalysis(data);
    displayKongwangAnalysis(data);
}

function displayWuxingAnalysis(data) {
    // 五行强弱计算需要实现
    const wuxingTypes = ['mu', 'huo', 'tu', 'jin', 'shui'];
    wuxingTypes.forEach(type => {
        const strengthElement = document.getElementById(`wuxing-${type}`);
        const barElement = document.getElementById(`wuxing-${type}-bar`);
        
        if (strengthElement && barElement) {
            strengthElement.textContent = '待计算';
            barElement.style.width = '0%';
            barElement.className = `wuxing-bar-fill ${getWuxingClassFromType(type)}`;
        }
    });
}

function getWuxingClassFromType(type) {
    const map = {
        'mu': 'wood',
        'huo': 'fire',
        'tu': 'earth',
        'jin': 'metal',
        'shui': 'water'
    };
    return map[type] || '';
}

function displayShenshaAnalysis(data) {
    const container = document.getElementById('shensha-list');
    if (container) {
        container.innerHTML = '<div class="shensha-placeholder">神煞算法待实现，API接口已预留</div>';
    }
}

function displayChangshengAnalysis(data) {
    const container = document.getElementById('changsheng-grid');
    if (container) {
        let html = '';
        
        // 自坐长生
        html += `
            <div class="changsheng-item">
                <div class="changsheng-title">自坐长生</div>
                <div class="changsheng-content">
                    年柱: ${data.nayin_changsheng?.year?.nayin || ''} ${data.nayin_changsheng?.year?.position || ''}<br>
                    月柱: ${data.nayin_changsheng?.month?.nayin || ''} ${data.nayin_changsheng?.month?.position || ''}<br>
                    日柱: ${data.nayin_changsheng?.day?.nayin || ''} ${data.nayin_changsheng?.day?.position || ''}<br>
                    时柱: ${data.nayin_changsheng?.hour?.nayin || ''} ${data.nayin_changsheng?.hour?.position || ''}
                </div>
            </div>
        `;
        
        container.innerHTML = html;
    }
}

function displayKongwangAnalysis(data) {
    const container = document.getElementById('kongwang-list');
    if (container) {
        container.innerHTML = '<div class="kongwang-placeholder">空亡算法待实现，API接口已预留</div>';
    }
}

// ===== 显示三垣 =====
function displaySanyuan(data) {
    const sanyuanTypes = ['taiyuan', 'minggong', 'shengong'];
    
    sanyuanTypes.forEach(type => {
        const ganzhiElement = document.getElementById(`${type}-ganzhi`);
        const nayinElement = document.getElementById(`${type}-nayin`);
        const changshengElement = document.getElementById(`${type}-changsheng`);
        
        const sanyuanData = data[type] || {};
        
        if (ganzhiElement) {
            ganzhiElement.textContent = sanyuanData.ganzhi || '';
        }
        
        if (nayinElement) {
            nayinElement.textContent = sanyuanData.nayin || '';
        }
        
        if (changshengElement && sanyuanData.changsheng) {
            changshengElement.textContent = `${sanyuanData.changsheng.position || ''} (${sanyuanData.changsheng.ji_xiong || ''})`;
        } else if (changshengElement) {
            changshengElement.textContent = '';
        }
    });
}

// ===== 显示年纳音坐支长生 =====
function displayNayinChangsheng(data) {
    const container = document.getElementById('nayin-changsheng-grid');
    if (container && data.nian_gan_changsheng) {
        const changshengData = data.nian_gan_changsheng;
        let html = '';
        
        if (changshengData.month_zhi) {
            html += `
                <div class="nayin-changsheng-item">
                    <div class="nayin-changsheng-title">月支</div>
                    <div class="nayin-changsheng-content">
                        ${changshengData.month_zhi.nayin || ''} ${changshengData.month_zhi.position || ''} (${changshengData.month_zhi.ji_xiong || ''})
                    </div>
                </div>
            `;
        }
        
        if (changshengData.day_zhi) {
            html += `
                <div class="nayin-changsheng-item">
                    <div class="nayin-changsheng-title">日支</div>
                    <div class="nayin-changsheng-content">
                        ${changshengData.day_zhi.nayin || ''} ${changshengData.day_zhi.position || ''} (${changshengData.day_zhi.ji_xiong || ''})
                    </div>
                </div>
            `;
        }
        
        if (changshengData.hour_zhi) {
            html += `
                <div class="nayin-changsheng-item">
                    <div class="nayin-changsheng-title">时支</div>
                    <div class="nayin-changsheng-content">
                        ${changshengData.hour_zhi.nayin || ''} ${changshengData.hour_zhi.position || ''} (${changshengData.hour_zhi.ji_xiong || ''})
                    </div>
                </div>
            `;
        }
        
        container.innerHTML = html;
    }
}

// ===== 时间线功能 =====
function initTimeline(data) {
    updateCurrentYear();
    updateTimeline();
    updateTimelineInfo();
}

function changeYear(delta) {
    currentYear += delta;
    updateCurrentYear();
    updateTimeline();
    updateTimelineInfo();
}

function updateCurrentYear() {
    const element = document.getElementById('current-year');
    if (element) {
        element.textContent = `${currentYear}年`;
    }
}

function updateTimeline() {
    const container = document.getElementById('timeline-list');
    if (!container) return;
    
    // 生成大运周期（示例数据，需要API实现）
    let html = '';
    for (let i = -2; i <= 2; i++) {
        const year = currentYear + i;
        const isActive = i === 0;
        html += `
            <div class="timeline-item ${isActive ? 'active' : ''}" data-year="${year}">
                <div class="timeline-year">${year}年</div>
                <div class="timeline-ganzhi">待计算</div>
            </div>
        `;
    }
    
    container.innerHTML = html;
    
    // 添加点击事件
    container.querySelectorAll('.timeline-item').forEach(item => {
        item.addEventListener('click', function() {
            const year = parseInt(this.getAttribute('data-year'));
            currentYear = year;
            updateCurrentYear();
            updateTimeline();
            updateTimelineInfo();
        });
    });
}

function updateTimelineInfo() {
    const dayunElement = document.getElementById('current-dayun');
    const xiaoyunElement = document.getElementById('current-xiaoyun');
    const liunianElement = document.getElementById('current-liunian');
    
    // 这些需要API实现，暂时显示预留信息
    if (dayunElement) dayunElement.textContent = '待计算（API预留）';
    if (xiaoyunElement) xiaoyunElement.textContent = '待计算（API预留）';
    if (liunianElement) liunianElement.textContent = `${currentYear}年流年（API预留）`;
}

// ===== 分析标签页切换 =====
function switchAnalysisTab(tabId) {
    // 更新标签页按钮状态
    document.querySelectorAll('.analysis-tab').forEach(tab => {
        tab.classList.remove('active');
    });
    
    const activeTab = document.querySelector(`.analysis-tab[data-tab="${tabId}"]`);
    if (activeTab) {
        activeTab.classList.add('active');
    }
    
    // 更新内容显示
    document.querySelectorAll('.analysis-section').forEach(section => {
        section.classList.remove('active');
    });
    
    const activeSection = document.getElementById(`${tabId}-analysis`);
    if (activeSection) {
        activeSection.classList.add('active');
    }
}

// ===== 底部操作功能 =====
function copyResult() {
    if (!currentRecord) {
        alert('没有可复制的数据');
        return;
    }
    
    const text = `
禄命排盘结果
姓名: ${currentRecord.name || '匿名'}
阳历: ${currentRecord.fullData?.solar_date || ''}
农历: ${currentRecord.fullData?.lunar_date || ''}
四柱: ${currentRecord.fullData?.year || ''} ${currentRecord.fullData?.month || ''} ${currentRecord.fullData?.day || ''} ${currentRecord.fullData?.hour || ''}
    `.trim();
    
    navigator.clipboard.writeText(text).then(() => {
        alert('已复制到剪贴板');
    }).catch(err => {
        console.error('复制失败:', err);
        alert('复制失败，请手动复制');
    });
}

function addNote() {
    alert('笔记功能待实现');
}