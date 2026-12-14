// 購物車頁：讀取數量 → 呼叫 /api/quote → 顯示金額
function money(n) {
  return "NT$ " + n;
}

async function calculate() {
  const items = [];
  document.querySelectorAll("input.qty").forEach((el) => {
    const qty = parseInt(el.value, 10);
    if (qty > 0) items.push({ sku: el.dataset.sku, qty: qty });
  });
  const code = document.getElementById("discount-code").value.trim();
  const errorEl = document.getElementById("error");
  errorEl.textContent = "";
  if (items.length === 0) {
    errorEl.textContent = "請至少選擇一項商品";
    return;
  }
  const resp = await fetch("/api/quote", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ items: items, discount_code: code || null }),
  });
  const data = await resp.json();
  if (!resp.ok) {
    errorEl.textContent = typeof data.detail === "string" ? data.detail : "輸入有誤";
    return;
  }
  document.getElementById("subtotal").textContent = money(data.subtotal);
  document.getElementById("discount").textContent = money(data.discount);
  document.getElementById("tax").textContent = money(data.tax);
  document.getElementById("total").textContent = money(data.total);
}

document.getElementById("calc").addEventListener("click", calculate);
