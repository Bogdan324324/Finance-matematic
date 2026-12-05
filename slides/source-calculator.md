
## ИСХОДНЫЙ КОД ПРОГРАММ

### 2. Программа расчёта кредита:

```javascript
function calculateCredit() {
    const P = parseFloat(document.getElementById('calc-p').value) || 0;
    const rate = parseFloat(document.getElementById('calc-i').value) || 0;
    const i = rate / 100;
    
    const startStr = document.getElementById('calc-date-start').value;
    const endStr = document.getElementById('calc-date-end').value;
    
    const startDate = new Date(startStr);
    const endDate = new Date(endStr);
    
    // Точное число дней
    const exactDays = Math.round((endDate - startDate) / (1000 * 60 * 60 * 24));
    // Приближенное число дней (по 30 дней в месяце)
    const approxDays = (endDate.getFullYear() - startDate.getFullYear()) * 360 
                     + (endDate.getMonth() - startDate.getMonth()) * 30 
                     + (endDate.getDate() - startDate.getDate());

    const practice = document.getElementById('calc-practice').value;
    const type = document.getElementById('calc-type').value;
    
    let n = 0;
    if (practice === 'english') n = exactDays / 365;
    else if (practice === 'french') n = exactDays / 360;
    else if (practice === 'german') n = approxDays / 360;
    
    let S = 0;
    if (type === 'simple') S = P * (1 + n * i);
    else S = P * Math.pow((1 + i), n);
    
    // Вывод результата
    const formatMoney = (val) => Math.round(val).toLocaleString('ru-RU') + ' ₽';
    document.getElementById('res-s').textContent = formatMoney(S);
}