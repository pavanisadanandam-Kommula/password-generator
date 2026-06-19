// static/js/main.js

document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('generatorForm');
  const resultDiv = document.getElementById('result');
  const passwordEl = document.getElementById('generatedPassword');
  const copyBtn = document.getElementById('copyBtn');
  const toast = document.getElementById('toast');
  const strengthBar = document.getElementById('strengthBar');
  const strengthLabel = document.getElementById('strengthLabel');
  const charCountEl = document.getElementById('charCount');
  const numCountEl = document.getElementById('numCount');
  const symCountEl = document.getElementById('symCount');
  const scoreEl = document.getElementById('score');

  const mapScoreToLabel = (score) => {
    if (score <= 30) return 'Weak';
    if (score <= 55) return 'Medium';
    if (score <= 80) return 'Strong';
    return 'Very Strong';
  };

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const length = parseInt(document.getElementById('length').value, 10);
    const include_upper = document.getElementById('upper').checked;
    const include_lower = document.getElementById('lower').checked;
    const include_numbers = document.getElementById('numbers').checked;
    const include_symbols = document.getElementById('symbols').checked;
    const baseText = document.getElementById('baseText').value;

    // Basic validation
    if (isNaN(length) || length < 8 || length > 64) {
      alert('Length must be between 8 and 64');
      return;
    }
    if (!include_upper && !include_lower && !include_numbers && !include_symbols) {
      alert('Select at least one character type');
      return;
    }

    try {
      const response = await fetch('/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          length,
          include_upper,
          include_lower,
          include_numbers,
          include_symbols,
          base_text: baseText
        }),
      });
      const data = await response.json();
      if (!response.ok) {
        alert(data.error || 'Generation failed');
        return;
      }
      const { password, stats } = data;
      passwordEl.textContent = password;
      resultDiv.classList.remove('hidden');

      // Update strength UI
      strengthBar.value = stats.strength_score;
      strengthLabel.textContent = stats.strength_label;

      // Update stats
      charCountEl.textContent = stats.character_count;
      numCountEl.textContent = stats.number_count;
      symCountEl.textContent = stats.symbol_count;
      scoreEl.textContent = stats.strength_score;
    } catch (err) {
      console.error(err);
      alert('Error contacting server');
    }
  });

  copyBtn.addEventListener('click', async () => {
    const text = passwordEl.textContent;
    try {
      await navigator.clipboard.writeText(text);
      toast.classList.add('show');
      setTimeout(() => toast.classList.remove('show'), 2000);
    } catch (e) {
      console.error('Copy failed', e);
    }
  });
});
