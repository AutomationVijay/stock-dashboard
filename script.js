fetch('data.csv')
  .then(res => res.text())
  .then(data => {
    const rows = data.split('\n').slice(1);
    const table = document.querySelector("#table tbody");

    rows.forEach(r => {
      const cols = r.split(',');
      if(cols.length < 10) return;

      let signalClass = "";
      if(cols[10] === "BUY") signalClass = "buy";
      else if(cols[10] === "SELL") signalClass = "sell";
      else signalClass = "watch";

      const row = `
        <tr>
          <td>${cols[0]}</td>
          <td>${cols[1]}</td>
          <td>${cols[2]}</td>
          <td>${cols[3]}</td>
          <td>${cols[5]}</td>
          <td>${cols[6]}</td>
          <td>${cols[7]}</td>
          <td>${cols[8]}</td>
          <td>${cols[9]}</td>
          <td class="${signalClass}">${cols[10]}</td>
        </tr>
      `;
      table.innerHTML += row;
    });
  });