const API = 'http://127.0.0.1:8000/api'; // Адрес бэкенда

function getToken() {                   // Достаёт токен из памяти браузера
    return localStorage.getItem('token');
}

async function api(path, method, body) {    // отправляет запрос на сервер с помощью fetch и возвращает ответ
    const headers = { 'Content-Type': 'application/json' };
    const token = getToken();
    const isAuthPath = path === '/login/' || path === '/register/';
        if (token && !isAuthPath) {         //Если пользователь вошёл, добавляю токен в заголовок authorization, чтобы сервер узнал кто это
            headers['Authorization'] = 'Token ' + token;
  }
    const options = { method: method || 'GET', headers: headers };
        if (body) {
            options.body = JSON.stringify(body);    // данные в текст json (JSON.stringify), чтобы отправить на сервер
  }
    const response = await fetch(API + path, options);
        if (response.status === 401 && token && !isAuthPath) {
            localStorage.removeItem('token');
            window.location.href = 'login.html';
  }
    let data = null;
    if (response.status !== 204) {
        data = await response.json();
  }
    return { ok: response.ok, status: response.status, data: data };
}

function formatDate(iso) {
    return new Date(iso).toLocaleDateString('ru-RU', {
        day: 'numeric',
        month: 'long',
        year: 'numeric'
  });
}

function formatTime(iso) {
    return new Date(iso).toLocaleTimeString('ru-RU', {
        hour: '2-digit',
        minute: '2-digit'
  });
}
function imageTag(url) {    //HTML-тег картинки
  if (!url) {
    return '';
  }
  return '<img src="' + url + '" alt="" onerror="this.style.display=\'none\'">';
}

function eventCard(e) {     // Для сбора html плитки события с помощью шаблонной строки
  return `
    <a class= "card" href = "event.html?id = ${e.id}">
        <div class= "thumb"> ${imageTag(e.image_url)}</div>
        <div class= "card-body">
            <div class="meta">
            <span class="tag">${e.category_name}</span>
            <span>${formatDate(e.date)}</span>
            </div>
            <h3>${e.title}</h3>
        </div>
    </a>`;
}
function renderPager(boxId, data, page, goTo) {
    const box = document.getElementById(boxId);
    box.innerHTML = '';
    const pages = Math.ceil(data.count / 6);
    if (pages <= 1) {
        return;
    }
    const prev = document.createElement('button');
    prev.className = 'btn ghost';
    prev.textContent = 'Назад';
    prev.disabled = !data.previous;
    prev.onclick = function () {
        goTo(page - 1);
    };
    const info = document.createElement('span');
    info.textContent = page + ' / ' + pages;
    const next = document.createElement('button');
    next.className = 'btn ghost';
    next.textContent = 'Вперёд';
    next.disabled = !data.next;
    next.onclick = function () {
        goTo(page + 1);
    };
    box.append(prev, info, next);
}
function renderLayout(active) {         // Рисует шапку и меню на странице с помощью innerHTML
    const logged = getToken();
    let items = [
        ['index.html', 'events', 'События'],
        ['news.html', 'news', 'Новости']];
    if (logged) {
        items.push(['subscriptions.html', 'subs', 'Мои подписки']);
    }
    else 
        {
        items.push(['login.html', 'login', 'Вход']);
        items.push(['register.html', 'register', 'Регистрация']);
  }
    let links = '';
    items.forEach(function (item) {
        const cls = item[1] === active ? 'active' : '';
        links += '<a href="' + item[0] + '" class="' + cls + '">' + item[2] + '</a>';
  });
    if (logged) {
        links += '<a href="#" id="logout">Выйти</a>';}
    document.getElementById('header').innerHTML = `
        <div class="container nav">
        <a href="index.html" class="brand">Звёздный календарь</a>
        <nav class="links">${links}</nav>
        </div>`;
    const logout = document.getElementById('logout');       // удаление токена из памяти браузера (выход)
    if (logout) {
        logout.onclick = function (e) {
        e.preventDefault();
        localStorage.removeItem('token');
        window.location.href = 'index.html';
    };
  }
}
