// Personal Finance Tracker - Dashboard Application Logic
document.addEventListener("DOMContentLoaded", () => {
    // API Configuration
    const API_BASE = "";
    const CURRENT_USER_ID = 1;

    // Application Preferences State
    let currentCurrencyCode = localStorage.getItem("finora_currency") || "USD";
    let currentAccentStyle = localStorage.getItem("finora_accent") || "indigo";
    let userProfileState = JSON.parse(localStorage.getItem("finora_profile")) || {
        name: "Alex Morgan",
        email: "demo@financetracker.com"
    };

    // Currency Symbols mapping
    const currencySymbols = {
        USD: "$",
        EUR: "€",
        GBP: "£",
        INR: "₹",
        JPY: "¥"
    };

    // Accent Colors mapping
    const accentColors = {
        indigo: { green: "#197a52", dark: "#0e5438", bg: "#e6f3e9" },
        emerald: { green: "#059669", dark: "#047857", bg: "#d1fae5" },
        violet: { green: "#7c3aed", dark: "#6d28d9", bg: "#ede9fe" },
        cyan: { green: "#0891b2", dark: "#0e7490", bg: "#cffafe" }
    };

    // DOM Elements
    const netBalanceEl = document.getElementById("netBalance");
    const totalIncomeEl = document.getElementById("totalIncome");
    const totalExpensesEl = document.getElementById("totalExpenses");
    const budgetCountEl = document.getElementById("budgetCount");
    const budgetGridEl = document.getElementById("budgetGrid");
    const transactionTableBody = document.getElementById("transactionTableBody");
    const searchInput = document.getElementById("searchInput");
    const typeFilter = document.getElementById("typeFilter");

    // Transaction Modal Elements
    const txModal = document.getElementById("txModal");
    const txForm = document.getElementById("txForm");
    const txModalTitle = document.getElementById("txModalTitle");
    const openAddTxModalBtn = document.getElementById("openAddTxModalBtn");
    const closeTxModalBtn = document.getElementById("closeTxModalBtn");
    const cancelTxModalBtn = document.getElementById("cancelTxModalBtn");

    // Budget Modal Elements
    const budgetModal = document.getElementById("budgetModal");
    const budgetForm = document.getElementById("budgetForm");
    const openBudgetModalBtn = document.getElementById("openBudgetModalBtn");
    const manageBudgetBtn = document.getElementById("manageBudgetBtn");
    const closeBudgetModalBtn = document.getElementById("closeBudgetModalBtn");
    const cancelBudgetModalBtn = document.getElementById("cancelBudgetModalBtn");

    // Settings Modal Elements
    const settingsModal = document.getElementById("settingsModal");
    const settingsForm = document.getElementById("settingsForm");
    const openSettingsBtn = document.getElementById("openSettingsBtn");
    const headerSettingsBtn = document.getElementById("headerSettingsBtn");
    const closeSettingsModalBtn = document.getElementById("closeSettingsModalBtn");
    const cancelSettingsModalBtn = document.getElementById("cancelSettingsModalBtn");
    const currencySelect = document.getElementById("currencySelect");
    const accentColorSelect = document.getElementById("accentColorSelect");
    const exportCsvBtn = document.getElementById("exportCsvBtn");
    const exportJsonBtn = document.getElementById("exportJsonBtn");

    // Profile Modal Elements
    const profileModal = document.getElementById("profileModal");
    const profileForm = document.getElementById("profileForm");
    const profileCardBtn = document.getElementById("profileCardBtn");
    const closeProfileModalBtn = document.getElementById("closeProfileModalBtn");
    const cancelProfileModalBtn = document.getElementById("cancelProfileModalBtn");
    const userNameEl = document.getElementById("userName");
    const greetingNameEl = document.getElementById("greetingName");
    const avatarInitialsEl = document.getElementById("avatarInitials");
    const profileModalAvatar = document.getElementById("profileModalAvatar");
    const profileModalName = document.getElementById("profileModalName");
    const profileModalEmail = document.getElementById("profileModalEmail");
    const profileNameInput = document.getElementById("profileNameInput");
    const profileEmailInput = document.getElementById("profileEmailInput");
    const profileTxCount = document.getElementById("profileTxCount");

    // Chart Instances
    let categoryExpenseChartInstance = null;
    let cashFlowChartInstance = null;

    // Toast Notification Helper
    function showToast(message, type = "info") {
        const container = document.getElementById("toastContainer");
        const toast = document.createElement("div");
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `<i class="fa-solid fa-${type === 'success' ? 'circle-check' : 'circle-info'}"></i> ${message}`;
        container.appendChild(toast);
        setTimeout(() => {
            toast.style.opacity = "0";
            setTimeout(() => toast.remove(), 300);
        }, 3500);
    }

    // Format Currency dynamically based on selected setting
    function formatCurrency(amount) {
        try {
            return new Intl.NumberFormat("en-US", {
                style: "currency",
                currency: currentCurrencyCode
            }).format(amount);
        } catch (e) {
            const sym = currencySymbols[currentCurrencyCode] || "$";
            return `${sym}${parseFloat(amount).toFixed(2)}`;
        }
    }

    // Format Date
    function formatDate(dateStr) {
        if (!dateStr) return "";
        const parts = dateStr.split("-");
        if (parts.length === 3) {
            const dateObj = new Date(parts[0], parts[1] - 1, parts[2]);
            return dateObj.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" });
        }
        return dateStr;
    }

    // Update Currency Labels in Modals
    function updateCurrencyLabels() {
        const sym = currencySymbols[currentCurrencyCode] || "$";
        document.querySelectorAll(".currency-label").forEach(el => el.textContent = sym);
    }

    // Apply Accent Theme
    function applyAccentTheme(themeKey) {
        const theme = accentColors[themeKey] || accentColors.indigo;
        document.documentElement.style.setProperty("--green", theme.green);
        document.documentElement.style.setProperty("--green-dark", theme.dark);
    }

    // Fetch Profile from DB
    async function loadProfileFromDB() {
        try {
            const res = await fetch(`${API_BASE}/api/users/profile?user_id=${CURRENT_USER_ID}`);
            if (res.ok) {
                const userData = await res.json();
                userProfileState.name = userData.name;
                userProfileState.email = userData.email;
                localStorage.setItem("finora_profile", JSON.stringify(userProfileState));
                updateProfileUI();
            }
        } catch (err) {
            console.error("Error loading profile from DB:", err);
        }
    }

    // Update Profile UI Elements
    function updateProfileUI() {
        const name = userProfileState.name || "Alex Morgan";
        const email = userProfileState.email || "demo@financetracker.com";

        // Initials (e.g. Alex Morgan -> AM)
        const parts = name.trim().split(" ");
        const initials = parts.length >= 2 
            ? (parts[0][0] + parts[parts.length - 1][0]).toUpperCase()
            : name.substring(0, 2).toUpperCase();

        userNameEl.textContent = name;
        greetingNameEl.textContent = parts[0];
        avatarInitialsEl.textContent = initials;
        profileModalAvatar.textContent = initials;
        profileModalName.textContent = name;
        profileModalEmail.textContent = email;
        profileNameInput.value = name;
        profileEmailInput.value = email;
    }

    // Set today's date in form
    document.getElementById("txDate").valueAsDate = new Date();

    // --- Fetch & Update Dashboard Summary ---
    async function loadSummary() {
        try {
            const res = await fetch(`${API_BASE}/api/summary?user_id=${CURRENT_USER_ID}`);
            if (!res.ok) throw new Error("Failed to fetch financial summary");
            const data = await res.json();

            // Update Metric Cards
            netBalanceEl.textContent = formatCurrency(data.net_balance);
            totalIncomeEl.textContent = formatCurrency(data.total_income);
            totalExpensesEl.textContent = formatCurrency(data.total_expense);
            budgetCountEl.textContent = `${data.budget_performance.length} configured`;

            // Balance Health Badge
            const balanceHealthEl = document.getElementById("balanceHealth");
            if (data.net_balance >= 0) {
                balanceHealthEl.className = "badge badge-success";
                balanceHealthEl.innerHTML = `<i class="fa-solid fa-arrow-trend-up"></i> Positive surplus`;
            } else {
                balanceHealthEl.className = "badge badge-danger";
                balanceHealthEl.innerHTML = `<i class="fa-solid fa-arrow-trend-down"></i> Deficit warning`;
            }

            // Render Charts
            renderCategoryChart(data.expense_by_category);
            renderCashFlowChart(data.total_income, data.total_expense);

            // Render Budget Progress Cards
            renderBudgets(data.budget_performance);

            // Render AI Financial Insights
            loadAIInsights();

        } catch (err) {
            console.error("Error loading summary:", err);
            showToast("Failed to connect to backend server.", "danger");
        }
    }

    // --- Fetch & Render AI Financial Insights ---
    async function loadAIInsights() {
        try {
            const res = await fetch(`${API_BASE}/api/insights/ai-advisor?user_id=${CURRENT_USER_ID}`);
            if (!res.ok) return;
            const data = await res.json();

            const healthScoreEl = document.getElementById("aiHealthScore");
            const statusLevelEl = document.getElementById("aiStatusLevel");
            const listEl = document.getElementById("aiRecommendationsList");

            if (healthScoreEl) healthScoreEl.textContent = `Health Score: ${data.health_score}/100`;
            if (statusLevelEl) {
                statusLevelEl.textContent = data.status_level;
                statusLevelEl.className = `badge ${data.health_score >= 65 ? 'badge-success' : 'badge-danger'}`;
            }

            if (listEl && data.recommendations) {
                listEl.innerHTML = data.recommendations.map(rec => `
                    <div style="padding: 10px 14px; background: #ffffff; border-radius: 8px; border: 1px solid #e2e8f0; font-size: 13px; font-weight: 500; color: #1e293b;">
                        ${rec}
                    </div>
                `).join("");
            }
        } catch (err) {
            console.error("Error loading AI insights:", err);
        }
    }

    // --- Render Category Expense Chart ---
    function renderCategoryChart(expenseData) {
        const ctx = document.getElementById("categoryExpenseChart").getContext("2d");
        
        if (categoryExpenseChartInstance) {
            categoryExpenseChartInstance.destroy();
        }

        if (!expenseData || expenseData.length === 0) {
            ctx.clearRect(0, 0, 300, 300);
            return;
        }

        const labels = expenseData.map(item => item.category);
        const values = expenseData.map(item => parseFloat(item.amount));
        
        const colors = [
            '#197a52', '#286449', '#e5a13b', '#dc675e', 
            '#58a37c', '#7c3aed', '#0891b2', '#ea580c'
        ];

        categoryExpenseChartInstance = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: labels,
                datasets: [{
                    data: values,
                    backgroundColor: colors.slice(0, labels.length),
                    borderWidth: 2,
                    borderColor: '#ffffff'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'right',
                        labels: { color: '#45534c', font: { family: 'Manrope', size: 12 } }
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return ` ${context.label}: ${formatCurrency(context.raw)}`;
                            }
                        }
                    }
                },
                cutout: '70%'
            }
        });
    }

    // --- Render Cash Flow Bar Chart ---
    function renderCashFlowChart(income, expense) {
        const ctx = document.getElementById("cashFlowChart").getContext("2d");

        if (cashFlowChartInstance) {
            cashFlowChartInstance.destroy();
        }

        cashFlowChartInstance = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: ['Total Income', 'Total Expenses'],
                datasets: [{
                    label: 'Amount',
                    data: [parseFloat(income), parseFloat(expense)],
                    backgroundColor: ['#197a52', '#d4594d'],
                    borderRadius: 8,
                    barThickness: 45
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return ` ${context.dataset.label}: ${formatCurrency(context.raw)}`;
                            }
                        }
                    }
                },
                scales: {
                    x: { ticks: { color: '#7a847f' }, grid: { display: false } },
                    y: { ticks: { color: '#7a847f' }, grid: { color: '#e6e9e6' } }
                }
            }
        });
    }

    // --- Render Budget Performance Grid ---
    function renderBudgets(budgets) {
        if (!budgets || budgets.length === 0) {
            budgetGridEl.innerHTML = `<div class="empty-state">No monthly budget limits set yet. Click "New budget" to start tracking!</div>`;
            return;
        }

        budgetGridEl.innerHTML = budgets.map(b => {
            const spent = parseFloat(b.spent);
            const limit = parseFloat(b.monthly_limit);
            const pct = Math.min(b.percentage, 100);

            let colorClass = "green";
            let statusBadge = `<span class="badge badge-success">${b.percentage}% spent</span>`;

            if (b.percentage >= 100) {
                colorClass = "red";
                statusBadge = `<span class="badge badge-danger">EXCEEDED BY ${formatCurrency(spent - limit)}</span>`;
            } else if (b.percentage >= 80) {
                colorClass = "amber";
                statusBadge = `<span class="badge badge-warning">Near limit (${b.percentage}%)</span>`;
            }

            return `
                <div class="budget-item-card">
                    <div class="budget-item-header">
                        <span class="budget-cat-name">${b.category}</span>
                        ${statusBadge}
                    </div>
                    <div class="progress-bar-bg">
                        <div class="progress-fill ${colorClass}" style="width: ${pct}%"></div>
                    </div>
                    <div class="budget-values">
                        <span>Spent: <strong>${formatCurrency(spent)}</strong></span>
                        <span>Limit: <strong>${formatCurrency(limit)}</strong></span>
                    </div>
                </div>
            `;
        }).join("");
    }

    // --- Fetch & Render Transactions Table ---
    let currentTransactions = [];

    async function loadTransactions() {
        try {
            const typeVal = typeFilter.value;
            const searchVal = searchInput.value.trim();

            let url = `${API_BASE}/api/transactions?user_id=${CURRENT_USER_ID}`;
            if (typeVal) url += `&type=${typeVal}`;
            if (searchVal) url += `&search=${encodeURIComponent(searchVal)}`;

            const res = await fetch(url);
            if (!res.ok) throw new Error("Failed to fetch transactions");
            currentTransactions = await res.json();
            profileTxCount.textContent = currentTransactions.length;

            if (currentTransactions.length === 0) {
                transactionTableBody.innerHTML = `<tr><td colspan="6" style="text-align: center; color: var(--muted); padding: 24px;">No transactions found matching your filter.</td></tr>`;
                return;
            }

            transactionTableBody.innerHTML = currentTransactions.map(tx => {
                const isIncome = tx.type === "income";
                const amountClass = isIncome ? "income-color" : "expense-color";
                const amountPrefix = isIncome ? "+" : "-";

                return `
                    <tr>
                        <td>${formatDate(tx.date)}</td>
                        <td>
                            <span class="tx-title">${escapeHtml(tx.title)}</span>
                            <span class="tx-category">${escapeHtml(tx.category)}</span>
                        </td>
                        <td>
                            <span class="badge ${isIncome ? 'badge-success' : 'badge-danger'}">
                                ${tx.type.toUpperCase()}
                            </span>
                        </td>
                        <td class="tx-amount ${amountClass}">${amountPrefix}${formatCurrency(tx.amount)}</td>
                        <td style="color: var(--muted); font-size: 11px;">${escapeHtml(tx.notes || "-")}</td>
                        <td>
                            <button class="btn-icon-only delete-tx-btn" data-id="${tx.id}" title="Delete transaction">
                                <i class="fa-solid fa-trash-can"></i>
                            </button>
                        </td>
                    </tr>
                `;
            }).join("");

            // Attach delete listeners
            document.querySelectorAll(".delete-tx-btn").forEach(btn => {
                btn.addEventListener("click", async (e) => {
                    const txId = e.currentTarget.getAttribute("data-id");
                    if (confirm("Are you sure you want to delete this transaction?")) {
                        await deleteTransaction(txId);
                    }
                });
            });

        } catch (err) {
            console.error("Error loading transactions:", err);
        }
    }

    // Helper to sanitize text
    function escapeHtml(str) {
        return str ? str.replace(/[&<>"']/g, function(m) {
            return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;' }[m];
        }) : '';
    }

    // --- Delete Transaction ---
    async function deleteTransaction(txId) {
        try {
            const res = await fetch(`${API_BASE}/api/transactions/${txId}?user_id=${CURRENT_USER_ID}`, {
                method: "DELETE"
            });
            if (res.ok) {
                showToast("Transaction deleted successfully", "success");
                loadSummary();
                loadTransactions();
            } else {
                showToast("Failed to delete transaction", "danger");
            }
        } catch (err) {
            console.error("Delete error:", err);
            showToast("Network error while deleting transaction", "danger");
        }
    }

    // --- Transaction Modal Handlers ---
    openAddTxModalBtn.addEventListener("click", () => {
        txForm.reset();
        document.getElementById("txId").value = "";
        document.getElementById("txDate").valueAsDate = new Date();
        txModalTitle.innerHTML = `<i class="fa-solid fa-plus-circle"></i> Add transaction`;
        txModal.classList.add("active");
    });

    closeTxModalBtn.addEventListener("click", () => txModal.classList.remove("active"));
    cancelTxModalBtn.addEventListener("click", () => txModal.classList.remove("active"));

    // --- Budget Modal Handlers ---
    const openBudgetModalHandler = () => {
        budgetForm.reset();
        budgetModal.classList.add("active");
    };

    openBudgetModalBtn.addEventListener("click", openBudgetModalHandler);
    manageBudgetBtn.addEventListener("click", openBudgetModalHandler);
    closeBudgetModalBtn.addEventListener("click", () => budgetModal.classList.remove("active"));
    cancelBudgetModalBtn.addEventListener("click", () => budgetModal.classList.remove("active"));

    // --- Settings Modal Handlers ---
    const openSettingsModalHandler = () => {
        currencySelect.value = currentCurrencyCode;
        accentColorSelect.value = currentAccentStyle;
        settingsModal.classList.add("active");
    };

    if (openSettingsBtn) openSettingsBtn.addEventListener("click", openSettingsModalHandler);
    if (headerSettingsBtn) headerSettingsBtn.addEventListener("click", openSettingsModalHandler);
    closeSettingsModalBtn.addEventListener("click", () => settingsModal.classList.remove("active"));
    cancelSettingsModalBtn.addEventListener("click", () => settingsModal.classList.remove("active"));

    // Handle Settings Form Submit
    settingsForm.addEventListener("submit", (e) => {
        e.preventDefault();
        currentCurrencyCode = currencySelect.value;
        currentAccentStyle = accentColorSelect.value;

        localStorage.setItem("finora_currency", currentCurrencyCode);
        localStorage.setItem("finora_accent", currentAccentStyle);

        applyAccentTheme(currentAccentStyle);
        updateCurrencyLabels();
        loadSummary();
        loadTransactions();

        settingsModal.classList.remove("active");
        showToast("Settings and preferences saved!", "success");
    });

    // Export CSV
    exportCsvBtn.addEventListener("click", () => {
        if (!currentTransactions || currentTransactions.length === 0) {
            showToast("No transactions to export.", "danger");
            return;
        }

        const headers = ["ID", "Date", "Title", "Type", "Category", "Amount", "Notes"];
        const rows = currentTransactions.map(tx => [
            tx.id,
            tx.date,
            `"${(tx.title || '').replace(/"/g, '""')}"`,
            tx.type,
            `"${(tx.category || '').replace(/"/g, '""')}"`,
            tx.amount,
            `"${(tx.notes || '').replace(/"/g, '""')}"`
        ]);

        const csvContent = "data:text/csv;charset=utf-8," + [headers.join(","), ...rows.map(r => r.join(","))].join("\n");
        const encodedUri = encodeURI(csvContent);
        const link = document.createElement("a");
        link.setAttribute("href", encodedUri);
        link.setAttribute("download", `finora_transactions_${new Date().toISOString().slice(0,10)}.csv`);
        document.body.appendChild(link);
        link.click();
        link.remove();
        showToast("Transactions exported to CSV!", "success");
    });

    // Export JSON
    exportJsonBtn.addEventListener("click", () => {
        if (!currentTransactions || currentTransactions.length === 0) {
            showToast("No transactions to export.", "danger");
            return;
        }

        const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(currentTransactions, null, 2));
        const link = document.createElement("a");
        link.setAttribute("href", dataStr);
        link.setAttribute("download", `finora_transactions_${new Date().toISOString().slice(0,10)}.json`);
        document.body.appendChild(link);
        link.click();
        link.remove();
        showToast("Transactions exported to JSON!", "success");
    });

    // Reset / Clear All Database Data
    window.handleResetDatabase = async function(e) {
        if (e) e.preventDefault();
        if (confirm("Are you sure you want to delete ALL transactions and budgets from your database? This action cannot be undone.")) {
            try {
                const res = await fetch(`${API_BASE}/api/database/reset?user_id=${CURRENT_USER_ID}`, {
                    method: "DELETE"
                });
                if (res.ok) {
                    showToast("All transactions and budgets cleared!", "success");
                    settingsModal.classList.remove("active");
                    loadSummary();
                    loadTransactions();
                } else {
                    showToast("Failed to clear database data", "danger");
                }
            } catch (err) {
                console.error("Reset DB error:", err);
                showToast("Network error resetting database", "danger");
            }
        }
    };

    const resetDbBtn = document.getElementById("resetDbBtn");
    if (resetDbBtn) {
        resetDbBtn.addEventListener("click", window.handleResetDatabase);
    }

    // --- Profile Modal Handlers ---
    if (profileCardBtn) {
        profileCardBtn.addEventListener("click", () => {
            updateProfileUI();
            profileModal.classList.add("active");
        });
    }

    closeProfileModalBtn.addEventListener("click", () => profileModal.classList.remove("active"));
    cancelProfileModalBtn.addEventListener("click", () => profileModal.classList.remove("active"));

    // Handle Profile Form Submit
    profileForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const payload = {
            name: profileNameInput.value.trim(),
            email: profileEmailInput.value.trim()
        };

        try {
            const res = await fetch(`${API_BASE}/api/users/profile?user_id=${CURRENT_USER_ID}`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            if (res.ok) {
                const userData = await res.json();
                userProfileState.name = userData.name;
                userProfileState.email = userData.email;
                localStorage.setItem("finora_profile", JSON.stringify(userProfileState));

                updateProfileUI();
                profileModal.classList.remove("active");
                showToast("Profile details saved to database!", "success");
            } else {
                const errData = await res.json();
                showToast(errData.detail || "Failed to update profile", "danger");
            }
        } catch (err) {
            console.error("Profile update error:", err);
            showToast("Network error updating profile", "danger");
        }
    });

    // --- Handle Transaction Form Submit ---
    txForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const payload = {
            title: document.getElementById("txTitle").value.trim(),
            amount: parseFloat(document.getElementById("txAmount").value),
            type: document.getElementById("txType").value,
            category: document.getElementById("txCategory").value,
            date: document.getElementById("txDate").value,
            notes: document.getElementById("txNotes").value.trim() || null
        };

        try {
            const res = await fetch(`${API_BASE}/api/transactions?user_id=${CURRENT_USER_ID}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            if (res.ok) {
                showToast("Transaction saved successfully!", "success");
                txModal.classList.remove("active");
                txForm.reset();
                loadSummary();
                loadTransactions();
            } else {
                const errData = await res.json();
                showToast(errData.detail || "Failed to save transaction", "danger");
            }
        } catch (err) {
            console.error("Submit error:", err);
            showToast("Network error submitting transaction", "danger");
        }
    });

    // --- Handle Budget Form Submit ---
    budgetForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const payload = {
            category: document.getElementById("budgetCategory").value,
            monthly_limit: parseFloat(document.getElementById("budgetLimit").value)
        };

        try {
            const res = await fetch(`${API_BASE}/api/budgets?user_id=${CURRENT_USER_ID}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            if (res.ok) {
                showToast(`Budget limit updated for ${payload.category}!`, "success");
                budgetModal.classList.remove("active");
                budgetForm.reset();
                loadSummary();
            } else {
                showToast("Failed to update budget limit", "danger");
            }
        } catch (err) {
            console.error("Budget error:", err);
            showToast("Network error saving budget", "danger");
        }
    });

    // --- Search & Filter Event Listeners ---
    let searchTimeout;
    searchInput.addEventListener("input", () => {
        clearTimeout(searchTimeout);
        searchTimeout = setTimeout(loadTransactions, 300);
    });

    typeFilter.addEventListener("change", loadTransactions);

    // Initializations
    applyAccentTheme(currentAccentStyle);
    updateCurrencyLabels();
    updateProfileUI();
    loadProfileFromDB();
    loadSummary();
    loadTransactions();
});
