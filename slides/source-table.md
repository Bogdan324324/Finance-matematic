## ИСХОДНЫЙ КОД ПРОГРАММ

### 1. Программа генерации таблицы дней года:

```javascript
function daysInMonth(month) {
    return 32 - new Date(2023, month, 32).getDate();
}

function generateTable() {
    const months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
    const monthNames = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 'Июл', 'Авг', 'Сен', 'Окт', 'Ноя', 'Дек'];
    const cumulativeDays = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334];

    let table = '<table><thead><tr><th>№</th>';
    monthNames.forEach(name => {
        table += '<th>' + name + '</th>';
    });
    table += '</tr></thead><tbody>';
    
    for (let day = 1; day <= 31; day++) {
        table += '<tr><td>' + day + '</td>';
        for (let month = 0; month < 12; month++) {
            if (day <= months[month]) {
                table += '<td>' + (cumulativeDays[month] + day) + '</td>';
            } else {
                table += '<td>—</td>';
            }
        }
        table += '</tr>';
    }
    table += '</tbody></table>';
    document.getElementById('tableContainer').innerHTML = table;
}