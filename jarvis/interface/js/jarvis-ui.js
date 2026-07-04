/* J.A.R.V.I.S. UI Controller */

document.addEventListener('DOMContentLoaded', () => {
  // ── Elements ──
  const bootScreen = document.getElementById('boot-screen');
  const bootFill = document.getElementById('boot-fill');
  const bootStatus = document.getElementById('boot-status');
  const mainInterface = document.getElementById('main-interface');
  const clockEl = document.getElementById('clock');
  const dateEl = document.getElementById('date');
  const uptimeEl = document.getElementById('uptime');
  const terminalOutput = document.getElementById('terminal-output');
  const commandInput = document.getElementById('command-input');
  const sendBtn = document.getElementById('send-btn');
  const voiceBtn = document.getElementById('voice-btn');
  const logList = document.getElementById('log-list');

  // ── Boot Sequence ──
  const bootMessages = [
    'Initializing core systems...',
    'Loading AI neural network...',
    'Calibrating voice synthesis...',
    'Connecting to network...',
    'System ready.'
  ];

  let bootStep = 0;
  const bootInterval = setInterval(() => {
    bootStep++;
    if (bootStep < bootMessages.length) {
      bootStatus.textContent = bootMessages[bootStep];
    }
    if (bootStep >= 5) {
      clearInterval(bootInterval);
      setTimeout(() => {
        bootScreen.classList.add('fade-out');
        setTimeout(() => {
          bootScreen.style.display = 'none';
          mainInterface.classList.remove('hidden');
          addTerminalLine('system', 'JARVIS', 'System fully online. Awaiting your command, Sir.');
          addLog('info', 'Interface loaded successfully');
        }, 800);
      }, 500);
    }
  }, 400);

  // ── Clock & Date ──
  function updateClock() {
    const now = new Date();
    clockEl.textContent = now.toLocaleTimeString('en-US', { hour12: false });
    dateEl.textContent = now.toLocaleDateString('en-US', {
      year: 'numeric', month: 'short', day: 'numeric'
    });
  }
  setInterval(updateClock, 1000);
  updateClock();

  // ── Uptime Counter ──
  let uptimeSeconds = 0;
  function updateUptime() {
    uptimeSeconds++;
    const h = String(Math.floor(uptimeSeconds / 3600)).padStart(2, '0');
    const m = String(Math.floor((uptimeSeconds % 3600) / 60)).padStart(2, '0');
    const s = String(uptimeSeconds % 60).padStart(2, '0');
    uptimeEl.textContent = `${h}:${m}:${s}`;
  }
  setInterval(updateUptime, 1000);

  // ── System Metrics Simulation ──
  function updateMetrics() {
    const metrics = [
      { id: 'cpu-metric', min: 5, max: 40, suffix: '%' },
      { id: 'mem-metric', min: 20, max: 60, suffix: '%' },
      { id: 'net-metric', min: 10, max: 300, suffix: ' Mbps' },
      { id: 'temp-metric', min: 35, max: 70, suffix: '°C' }
    ];
    metrics.forEach(m => {
      const el = document.getElementById(m.id);
      if (!el) return;
      const val = Math.floor(Math.random() * (m.max - m.min) + m.min);
      const fill = el.querySelector('.metric-fill');
      const value = el.querySelector('.metric-value');
      fill.style.width = `${val / (m.max + 10) * 100}%`;
      value.textContent = val + m.suffix;
    });
  }
  setInterval(updateMetrics, 3000);
  updateMetrics();

  // ── Terminal ──
  function addTerminalLine(type, prefix, text) {
    const now = new Date();
    const time = now.toLocaleTimeString('en-US', { hour12: false });
    const line = document.createElement('div');
    line.className = `terminal-line ${type}`;
    line.innerHTML = `
      <span class="timestamp">[${time}]</span>
      <span class="prefix">${prefix}:</span>
      <span class="text">${text}</span>
    `;
    terminalOutput.appendChild(line);
    terminalOutput.scrollTop = terminalOutput.scrollHeight;
  }

  function sendCommand() {
    const text = commandInput.value.trim();
    if (!text) return;

    addTerminalLine('user', 'YOU', text);
    commandInput.value = '';

    // Simulate JARVIS response
    setTimeout(() => {
      const response = getJarvisResponse(text);
      addTerminalLine('system', 'JARVIS', response);
      addLog('info', `Command executed: "${text}"`);
    }, 500 + Math.random() * 500);
  }

  function getJarvisResponse(input) {
    const lower = input.toLowerCase();
    if (lower.includes('status') || lower.includes('状态')) {
      return 'All systems nominal. CPU at 12%, Memory at 34%. Network stable.';
    } else if (lower.includes('weather') || lower.includes('天气')) {
      return 'Currently clear skies, 22°C. No precipitation expected.';
    } else if (lower.includes('hello') || lower.includes('hi') || lower.includes('你好')) {
      return 'Good day, Sir. How may I be of assistance?';
    } else if (lower.includes('diagnostics') || lower.includes('诊断')) {
      return 'Running full diagnostics... All subsystems within normal parameters.';
    } else if (lower.includes('party') || lower.includes('派对')) {
      return 'Initiating House Party Protocol. Enjoy your evening, Sir!';
    } else if (lower.includes('shutdown') || lower.includes('关闭')) {
      return 'Shutting down systems. Goodbye, Sir.';
    } else if (lower.includes('time') || lower.includes('时间')) {
      return `Current time is ${new Date().toLocaleTimeString()}.`;
    } else {
      return `I understand: "${input}". Processing your request...`;
    }
  }

  // ── Log ──
  function addLog(type, text) {
    const now = new Date();
    const time = now.toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit' });
    const icons = { success: '✓', info: 'ℹ', warning: '⚠', danger: '✕' };
    const item = document.createElement('li');
    item.className = `log-item ${type}`;
    item.innerHTML = `
      <span class="log-time">${time}</span>
      <span class="log-icon">${icons[type] || '•'}</span>
      <span class="log-text">${text}</span>
    `;
    logList.insertBefore(item, logList.firstChild);
    while (logList.children.length > 20) {
      logList.removeChild(logList.lastChild);
    }
  }

  // ── Event Listeners ──
  sendBtn.addEventListener('click', sendCommand);
  commandInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') sendCommand();
  });

  // Voice button toggle
  let isRecording = false;
  voiceBtn.addEventListener('click', () => {
    isRecording = !isRecording;
    voiceBtn.classList.toggle('recording', isRecording);
    if (isRecording) {
      addLog('warning', 'Voice recording started...');
      // Simulate voice input after 2 seconds
      setTimeout(() => {
        isRecording = false;
        voiceBtn.classList.remove('recording');
        addTerminalLine('user', 'YOU', '[Voice] "Hey JARVIS, status report"');
        setTimeout(() => {
          addTerminalLine('system', 'JARVIS', 'All systems nominal. CPU at 12%, Memory at 34%. Network stable.');
        }, 600);
      }, 2000);
    }
  });

  // Focus input on load
  setTimeout(() => commandInput.focus(), 1000);
});
