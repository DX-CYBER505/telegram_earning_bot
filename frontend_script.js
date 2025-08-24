const BACKEND_URL = 'http://localhost:5000'; // Update with Python backend URL after hosting

async function login() {
    const userId = document.getElementById('userId').value;
    if (!userId) {
        alert('Please enter your Telegram User ID');
        return;
    }
    try {
        const response = await fetch(`${BACKEND_URL}/user/${userId}`);
        const data = await response.json();
        if (data.error) {
            alert(data.error);
            return;
        }
        document.getElementById('login').classList.add('hidden');
        document.getElementById('dashboard').classList.remove('hidden');
        updateDashboard(data);
    } catch (error) {
        alert('Error logging in. Try again.');
    }
}

async function updateDashboard(user) {
    document.getElementById('balance').textContent = `Points: ${user.points} | USDT: ${user.usdt_balance}`;
    document.getElementById('stats').textContent = `Ads Watched: ${user.total_ads} | Referrals: ${user.referrals} | Total Points: ${user.total_points}`;
    const leaderboardResponse = await fetch(`${BACKEND_URL}/leaderboard`);
    const leaderboard = await leaderboardResponse.json();
    const leaderboardList = document.getElementById('leaderboard');
    leaderboardList.innerHTML = leaderboard.map((u, i) => `<li>${i + 1}. ${u.username} - ${u.points} points</li>`).join('');
}

async function watchAd() {
    const userId = document.getElementById('userId').value;
    try {
        const response = await fetch(`${BACKEND_URL}/ad?user_id=${userId}`);
        const data = await response.json();
        if (data.error) {
            document.getElementById('adStatus').textContent = data.error;
            return;
        }
        window.open(data.ad_url, '_blank');
        document.getElementById('adStatus').textContent = `Ad watched! Earned ${data.points} points.`;
        const userResponse = await fetch(`${BACKEND_URL}/user/${userId}`);
        const user = await userResponse.json();
        updateDashboard(user);
    } catch (error) {
        document.getElementById('adStatus').textContent = 'Error loading ad. Try again.';
    }
}

async function claimDaily() {
    const userId = document.getElementById('userId').value;
    try {
        const response = await fetch(`${BACKEND_URL}/claim_daily/${userId}`, { method: 'POST' });
        const data = await response.json();
        alert(data.message);
        if (!data.error) {
            const userResponse = await fetch(`${BACKEND_URL}/user/${userId}`);
            const user = await userResponse.json();
            updateDashboard(user);
        }
    } catch (error) {
        alert('Error claiming daily points.');
    }
}

async function claimFollow() {
    const userId = document.getElementById('userId').value;
    try {
        const response = await fetch(`${BACKEND_URL}/claim_follow/${userId}`, { method: 'POST' });
        const data = await response.json();
        if (data.url) {
            window.open(data.url, '_blank');
            alert('Follow the channel and click "Claim Follow Reward" again.');
        } else {
            alert(data.message);
            if (!data.error) {
                const userResponse = await fetch(`${BACKEND_URL}/user/${userId}`);
                const user = await userResponse.json();
                updateDashboard(user);
            }
        }
    } catch (error) {
        alert('Error claiming follow reward.');
    }
}