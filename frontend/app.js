const API = 'http://127.0.0.1:8000/api';

function getToken() {
  return localStorage.getItem('token');
}

async function api(path, method, body) {
  const headers = { 'Content-Type': 'application/json' };
  const token = getToken();
  if (token && path !== '/login/' && path !== '/register/') {
    headers['Authorization'] = 'Token ' + token;
  }
  const options = { method: method || 'GET', headers: headers };
  if (body) {
    options.body = JSON.stringify(body);
  }
  const response = await fetch(API + path, options);
  let data = null;
  if (response.status !== 204) {
    data = await response.json();
  }
  return { ok: response.ok, data: data };
}

function renderMenu() {
  let html = '<a href="index.html">События</a>';
  html += '<a href="news.html">Новости</a>';
  if (getToken()) {
    html += '<a href="subscriptions.html">Мои подписки</a>';
    html += '<a href="#" id="logout">Выйти</a>';
  } else {
    html += '<a href="login.html">Вход</a>';
    html += '<a href="register.html">Регистрация</a>';
  }
  document.getElementById('menu').innerHTML = html;
  const logout = document.getElementById('logout');
  if (logout) {
    logout.onclick = function () {
      localStorage.removeItem('token');
      window.location.href = 'index.html';
    };
  }
}