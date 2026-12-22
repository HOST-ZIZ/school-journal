<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>АСУ РСО. Классный журнал</title>
    <style>
        * { box-sizing: border-box; }
        body {
            font-family: "Segoe UI", Tahoma, Arial, sans-serif;
            font-size: 12px;
            margin: 0;
            background: #ffffff;
            color: #2b3540;
        }

        /* 1. Верхняя шапка АСУ РСО */
        .top-header {
            background: linear-gradient(to bottom, #6ca3d8 0%, #4b84bd 100%);
            color: #ffffff;
            padding: 8px 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
        }
        .brand-wrap { display: flex; align-items: center; gap: 10px; }
        .brand-logo {
            width: 34px;
            height: 34px;
            background: #ffffff;
            color: #1c5a99;
            border-radius: 3px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 8px;
            line-height: 1;
            box-shadow: 0 1px 2px rgba(0,0,0,0.18);
        }
        .brand-logo .bars {
            display: flex;
            align-items: flex-end;
            gap: 2px;
            height: 14px;
            margin-bottom: 2px;
        }
        .brand-logo .bars span {
            display: block;
            width: 4px;
            background: #1c5a99;
        }
        .brand-text { line-height: 1.25; }
        .brand-title { font-size: 11px; opacity: 0.92; letter-spacing: 0.3px; }
        .brand-school { font-size: 15px; font-weight: 600; }

        .user-block {
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 12px;
            flex-wrap: wrap;
        }
        .user-sep {
            width: 1px;
            height: 14px;
            background: rgba(255,255,255,0.45);
        }
        .user-block a {
            color: #ffffff;
            text-decoration: none;
            font-weight: 500;
        }
        .user-block a:hover { text-decoration: underline; }

        /* 2. Тёмно-синяя полоса навигации */
        .nav-toolbar {
            background: #2f69a3;
            padding: 0 16px;
            display: flex;
            gap: 4px;
            flex-wrap: wrap;
            border-top: 1px solid rgba(255,255,255,0.2);
            border-bottom: 1px solid #245382;
        }
        .nav-toolbar a {
            color: #e8f1fa;
            text-decoration: none;
            font-size: 12px;
            padding: 7px 12px;
            display: inline-block;
            border-bottom: 2px solid transparent;
        }
        .nav-toolbar a:hover {
            background: rgba(255,255,255,0.1);
            color: #ffffff;
        }
        .nav-toolbar a.active {
            color: #ffffff;
            font-weight: 600;
            border-bottom: 2px solid #ffffff;
            background: rgba(255,255,255,0.08);
        }

        /* 3. Светло-голубая полоса заголовка */
        .page-title-bar {
            background: #e1ebf4;
            border-bottom: 1px solid #cbd9e6;
            padding: 10px 18px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 10px;
        }
        .page-title-left { display: flex; align-items: center; gap: 10px; }
        .page-title-left .arrow-back {
            color: #ffffff;
            background: #c1d5e8;
            border-radius: 50%;
            width: 24px;
            height: 24px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 14px;
            font-weight: bold;
            text-decoration: none;
        }
        .page-title-heading { font-size: 20px; font-weight: 400; color: #4678a8; }
        .page-title-right { font-size: 11px; color: #5a748e; }

        .container { padding: 12px 18px 24px; }

        /* 4. Панель действий над фильтрами */
        .sub-actions-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 12px;
        }
        .sub-actions-left { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
        .sub-actions-right { display: flex; align-items: center; gap: 16px; font-size: 12px; color: #2f5578; }
        .sub-actions-right a { color: #2f5578; text-decoration: none; }
        .sub-actions-right a:hover { text-decoration: underline; }

        .btn-quick-edit {
            background: #f2f6fa;
            color: #1f4f7f;
            border: 1px solid #9ab8d5;
            font-size: 12px;
            font-weight: 600;
            padding: 5px 12px;
            border-radius: 2px;
            cursor: pointer;
            font-family: inherit;
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }
        .btn-quick-edit:hover { background: #e1ecf6; border-color: #4b84bd; }
        .btn-quick-edit.active {
            background: #fff3cd;
            color: #6d4f00;
            border-color: #d9a72c;
        }

        .mode-hint {
            font-size: 11px;
            color: #64748b;
            padding: 4px 8px;
            background: #f8fafc;
            border: 1px solid #dce6f1;
            border-radius: 2px;
        }
        .mode-hint.editing {
            background: #fff8e1;
            border-color: #f0c36d;
            color: #7c5800;
            font-weight: 600;
        }

        /* 5. Фильтры */
        .filter-row {
            display: flex;
            flex-wrap: wrap;
            gap: 18px;
            align-items: flex-end;
            margin-bottom: 14px;
        }
        .filter-field { display: flex; flex-direction: column; gap: 4px; min-width: 170px; }
        .filter-field label { font-size: 12px; font-weight: 600; color: #2b3540; }
        .filter-field select,
        .filter-field input[type="text"] {
            height: 30px;
            padding: 4px 8px;
            font-size: 12px;
            font-family: inherit;
            border: 1px solid #d0d7de;
            background: #f4f6f8;
            color: #2b3540;
            border-radius: 2px;
            outline: none;
        }
        .filter-field select:focus { background: #ffffff; border-color: #4b84bd; }
        .filter-field input[readonly] { background: #f4f6f8; color: #475569; }
        .btn-load {
            height: 30px;
            padding: 0 18px;
            background: #4b84bd;
            color: #ffffff;
            border: 1px solid #356ca3;
            border-radius: 2px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
        }
        .btn-load:hover { background: #3b73ab; }

        .access-banner {
            background: #fff8e1;
            color: #7c5800;
            border: 1px solid #f0c36d;
            padding: 7px 12px;
            margin-bottom: 10px;
            font-size: 12px;
            border-radius: 2px;
        }
        .last-edit-bar {
            background: #f0f6fc;
            border: 1px solid #cbd9e6;
            border-left: 3px solid #2f80cc;
            color: #2f5578;
            padding: 6px 12px;
            margin-bottom: 10px;
            font-size: 12px;
            border-radius: 2px;
        }
        .flash-msg {
            background: #e6f4ea;
            color: #1e6b34;
            border: 1px solid #b7e1c4;
            padding: 7px 12px;
            margin-bottom: 10px;
            font-size: 12px;
            border-radius: 2px;
        }

        /* 6. Таблица журнала с закреплённой колонкой Ученики */
        .table-wrap {
            width: 100%;
            overflow-x: auto;
            background: #ffffff;
            border-bottom: 8px solid #d9e6f2;
            position: relative;
        }
        table.journal-grid {
            border-collapse: separate;
            border-spacing: 0;
            width: max-content;
            min-width: 100%;
        }
        table.journal-grid th,
        table.journal-grid td {
            border-right: 1px solid #cbd9e6;
            border-bottom: 1px solid #cbd9e6;
            text-align: center;
            padding: 0;
        }
        table.journal-grid thead tr:first-child th { border-top: 1px solid #cbd9e6; }
        table.journal-grid th:first-child,
        table.journal-grid td:first-child { border-left: 1px solid #cbd9e6; }

        /* Sticky-фиксация фамилий и имён */
        th.header-student,
        td.student-name {
            position: sticky;
            left: 0;
            z-index: 2;
            box-shadow: 2px 0 4px -2px rgba(47, 105, 163, 0.25);
        }
        th.header-student {
            z-index: 4;
            background: #d8e5f2;
            color: #1f2d3d;
            width: 210px;
            min-width: 210px;
            text-align: center;
            padding: 8px 10px;
            font-weight: 600;
            font-size: 12px;
        }
        th.header-month {
            background: #d8e5f2;
            color: #1f2d3d;
            font-weight: 700;
            padding: 4px 6px;
            font-size: 12px;
        }
        th.header-day {
            background: #d8e5f2;
            color: #1f2d3d;
            font-weight: 600;
            font-size: 11px;
            height: 26px;
            width: 30px;
            min-width: 30px;
            line-height: 1.1;
            padding: 2px 1px;
        }
        th.header-day.has-work { width: 38px; min-width: 38px; }
        th.header-check {
            background: #d8e5f2;
            height: 24px;
            width: 30px;
            min-width: 30px;
            padding: 2px 0;
            white-space: nowrap;
        }
        .check-actions { display: inline-flex; align-items: center; justify-content: center; gap: 2px; }

        th.header-stat {
            background: #d8e5f2;
            color: #1f2d3d;
            width: 68px;
            min-width: 68px;
            font-size: 11px;
            font-weight: 700;
            padding: 4px;
            line-height: 1.25;
        }
        th.header-final {
            background: #d8e5f2;
            width: 68px;
            min-width: 68px;
            font-size: 11px;
            font-weight: 600;
            padding: 4px;
            color: #366ea6;
            line-height: 1.25;
        }

        .badge-k { display: block; font-size: 9px; font-weight: bold; color: #b71c1c; }
        .badge-s { display: block; font-size: 9px; font-weight: bold; color: #006064; }

        .check-btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 15px;
            height: 15px;
            background: #2f80cc;
            color: #ffffff;
            text-decoration: none;
            font-size: 9px;
            border-radius: 2px;
            font-weight: bold;
        }
        .check-btn:hover { background: #1d5d99; }

        .btn-del-work-mini {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            background: #dc3545;
            color: #ffffff;
            border: none;
            font-size: 9px;
            width: 14px;
            height: 14px;
            border-radius: 2px;
            cursor: pointer;
            padding: 0;
            line-height: 1;
        }
        .btn-del-work-mini:hover { background: #b02a37; }

        td.student-name {
            text-align: left;
            padding: 5px 10px;
            background: #ffffff;
            font-size: 12px;
            color: #2b3540;
            white-space: nowrap;
        }
        tbody tr:hover td.student-name,
        tbody tr:hover td.mark-cell,
        tbody tr:hover td.stat-cell,
        tbody tr:hover td.final-cell {
            background-color: #c9e2f5;
        }

        td.mark-cell {
            width: 30px;
            min-width: 30px;
            height: 27px;
            padding: 0;
            background: #ffffff;
        }
        input.mark-input {
            width: 100%;
            height: 26px;
            border: none;
            outline: none;
            background: transparent;
            text-align: center;
            font-size: 12px;
            font-weight: 600;
            color: #2b3540;
            font-family: inherit;
            cursor: text;
            padding: 0;
        }
        body.quick-edit-on input.mark-input:not(.locked-cell) { cursor: pointer; }
        input.mark-input:focus {
            background: #fffde7 !important;
            box-shadow: inset 0 0 0 1px #2f80cc;
        }

        td.stat-cell {
            font-weight: 600;
            font-size: 12px;
            background: #ffffff;
            width: 68px;
            min-width: 68px;
            color: #2b3540;
        }

        td.final-cell {
            width: 68px;
            min-width: 68px;
            height: 27px;
            padding: 0;
            background: #f6faff;
        }
        input.final-input {
            width: 100%;
            height: 26px;
            border: none;
            outline: none;
            background: transparent;
            text-align: center;
            font-size: 12px;
            font-weight: 700;
            color: #1c5a99;
            font-family: inherit;
            padding: 0;
        }
        input.final-input:focus { background: #fff9c4 !important; }
        input.final-input::placeholder { color: #9db7d1; font-weight: normal; font-size: 11px; }

        /* Цвета оценок: 5 — зелёный, 4 и 3 — синий, 2 — красный */
        .grade-color-5 { color: #1b8a2e !important; }
        .grade-color-4, .grade-color-3 { color: #1565c0 !important; }
        .grade-color-2 { color: #d32f2f !important; }

        .col-highlight { background-color: #dcebf7 !important; }

        .btn-save {
            background: #2f80cc;
            color: #ffffff;
            border: 1px solid #2063a3;
            font-weight: 600;
            cursor: pointer;
            padding: 7px 20px;
            font-size: 12px;
            border-radius: 2px;
            margin-top: 12px;
            font-family: inherit;
        }
        .btn-save:hover { background: #236cb0; }

        /* Всплывающее окно выбора оценки */
        #gradePickerMenu {
            display: none;
            position: fixed;
            background: #ffffff;
            border: 1px solid #8aa6c1;
            box-shadow: 0 3px 12px rgba(0,0,0,0.22);
            z-index: 1000;
            padding: 4px;
            width: 118px;
            border-radius: 2px;
        }
        #gradePickerMenu .picker-title {
            background: #d8e5f2;
            padding: 4px;
            font-size: 11px;
            font-weight: 700;
            color: #1f3d5a;
            text-align: center;
            border-bottom: 1px solid #b8cce4;
            margin-bottom: 4px;
        }
        #gradePickerMenu .picker-btn {
            display: block;
            width: 100%;
            padding: 5px 0;
            margin: 2px 0;
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: 2px;
            text-align: center;
            font-size: 12px;
            font-weight: 700;
            cursor: pointer;
            color: #1e293b;
        }
        #gradePickerMenu .picker-btn:hover {
            background: #2f80cc;
            color: #ffffff;
            border-color: #2f80cc;
        }
        #gradePickerMenu .picker-btn.btn-clear {
            background: #f1f5f9;
            color: #64748b;
            font-weight: 600;
        }
    </style>
</head>
<body>

<div class="top-header">
    <div class="brand-wrap">
        <div class="brand-logo" aria-hidden="true">
            <div class="bars">
                <span style="height:6px;"></span>
                <span style="height:12px;"></span>
                <span style="height:9px;"></span>
                <span style="height:14px;"></span>
            </div>
            <span>АСУ</span>
        </div>
        <div class="brand-text">
            <div class="brand-title">АСУ РСО</div>
            <div class="brand-school">Локальный электронный журнал</div>
        </div>
    </div>

    <div class="user-block">
        <span><strong>{{ fio }}</strong></span>
        <span class="user-sep"></span>
        <a href="/logout">Выход</a>
    </div>
</div>

<div class="nav-toolbar">
    <a href="/teacher" class="active">Журнал</a>
    <a href="/totals?class_id={{ selected_class or '' }}&subject_id={{ selected_subject or '' }}">Итоги</a>
    <a href="/report?class_id={{ selected_class or '' }}&period_id={{ selected_period or '' }}">Отчёты</a>
    {% if role == 'admin' %}
        <a href="/schedule">Расписание</a>
        <a href="/admin">Управление</a>
    {% endif %}
</div>

<div class="page-title-bar">
    <div class="page-title-left">
        <a href="/teacher" class="arrow-back" title="К началу">←</a>
        <span class="page-title-heading">Классный журнал</span>
    </div>
    <div class="page-title-right">
        Годовые, экзаменационные и итоговые оценки выставляются во вкладке «Итоги»
    </div>
</div>

<div class="container">
    {% with messages = get_flashed_messages(with_categories=true) %}
        {% if messages %}
            {% for cat, msg in messages %}
                <div class="flash-msg">{{ msg }}</div>
            {% endfor %}
        {% endif %}
    {% endwith %}

    <div class="sub-actions-bar">
        <div class="sub-actions-left">
            {% if selected_class and selected_subject and selected_period %}
                <button type="button" id="toggleQuickEditBtn" class="btn-quick-edit">
                    ✎ Режим быстрого редактирования
                </button>
                <span id="modeHint" class="mode-hint">
                    Обычный ввод с клавиатуры (окошко выбора выключено)
                </span>
            {% endif %}
        </div>
        <div class="sub-actions-right">
            <a href="/totals?class_id={{ selected_class or '' }}&subject_id={{ selected_subject or '' }}">Итоговые оценки</a>
            <a href="/report?class_id={{ selected_class or '' }}&period_id={{ selected_period or '' }}">Ведомость</a>
        </div>
    </div>

    <form method="GET" action="/teacher" class="filter-row" id="filterForm">
        <div class="filter-field">
            <label for="classSelect">Класс</label>
            <select id="classSelect" name="class_id" required onchange="document.getElementById('filterForm').submit();">
                <option value="">Выберите класс...</option>
                {% for c in classes %}
                    <option value="{{ c.id }}" {% if selected_class == c.id %}selected{% endif %}>{{ c.name }}</option>
                {% endfor %}
            </select>
        </div>

        <div class="filter-field">
            <label for="subjectSelect">Предмет</label>
            <select id="subjectSelect" name="subject_id" required>
                <option value="">Выберите предмет...</option>
                {% for s in subjects %}
                    <option value="{{ s.id }}" {% if selected_subject == s.id %}selected{% endif %}>{{ s.name }}</option>
                {% endfor %}
            </select>
        </div>

        <div class="filter-field">
            <label for="periodSelect">Период</label>
            <select id="periodSelect" name="period_id" required>
                <option value="">Выберите период...</option>
                {% for p in periods %}
                    <option value="{{ p.id }}" {% if selected_period == p.id %}selected{% endif %}>{{ p.name }}</option>
                {% endfor %}
            </select>
        </div>

        <div class="filter-field">
            <label>Учитель</label>
            <input type="text" value="{{ fio }}" readonly>
        </div>

        <button type="submit" class="btn-load">Открыть</button>
    </form>

    {% if selected_class and selected_subject and selected_period %}
        {% if access_mode == 'attendance_only' %}
            <div class="access-banner">
                <strong>Режим посещаемости (чужой предмет):</strong> Вы можете просматривать оценки и отмечать только отсутствие/опоздание (<strong>Н, У, О</strong>). Выставление оценок по этому предмету недоступно.
            </div>
        {% endif %}

        {% if last_edit %}
            <div class="last-edit-bar">
                <strong>Последнее внесение:</strong>
                {{ last_edit.user_fio }} ({{ last_edit.user_role }}) — {{ last_edit.updated_at }}
            </div>
        {% endif %}

        <form method="POST" action="/teacher" id="journalForm">
            <input type="hidden" name="action" value="save_journal">
            <input type="hidden" name="class_id" value="{{ selected_class }}">
            <input type="hidden" name="subject_id" value="{{ selected_subject }}">
            <input type="hidden" name="period_id" value="{{ selected_period }}">

            <div class="table-wrap">
                <table class="journal-grid" id="journalTable">
                    <thead>
                        <tr>
                            <th rowspan="3" class="header-student">Ученики</th>
                            {% for mg in month_groups %}
                                <th colspan="{{ mg.count }}" class="header-month">{{ mg.name }}</th>
                            {% endfor %}
                            <th rowspan="3" class="header-stat">Средняя<br>оценка</th>
                            <th rowspan="3" class="header-final" title="Оценка за выбранный период (вручную)">Оценка<br>за<br>период</th>
                        </tr>
                        <tr>
                            {% for les in lessons %}
                                <th class="header-day {% if les.lesson_type in ['control', 'test'] %}has-work{% endif %}" data-col="{{ loop.index0 }}" title="{{ les.topic }} ({{ les.lesson_date }})">
                                    {{ les.day_num }}
                                    {% if les.lesson_type == 'control' %}
                                        <span class="badge-k">К({{ les.weight }})</span>
                                    {% elif les.lesson_type == 'test' %}
                                        <span class="badge-s">С({{ les.weight }})</span>
                                    {% endif %}
                                </th>
                            {% endfor %}
                        </tr>
                        <tr>
                            {% for les in lessons %}
                                <th class="header-check" data-col="{{ loop.index0 }}">
                                    <span class="check-actions">
                                        <a href="/lesson/{{ les.id }}?period_id={{ selected_period }}" class="check-btn" title="Выставить оценки / Карточка урока">✔</a>
                                        {% if access_mode == 'full' and les.lesson_type in ['control', 'test'] %}
                                            <button type="button"
                                                    class="btn-del-work-mini"
                                                    onclick="deleteWorkFromJournal('{{ les.id }}')"
                                                    title="Удалить эту проверочную колонку">✕</button>
                                        {% endif %}
                                    </span>
                                </th>
                            {% endfor %}
                        </tr>
                    </thead>
                    <tbody>
                        {% for st in students %}
                            <tr>
                                <td class="student-name">{{ loop.index }}. {{ st.fio }}</td>
                                {% for les in lessons %}
                                    {% set c_val = cell_values.get((st.id, les.id), '') %}
                                    {% set locked_cell = (access_mode == 'attendance_only' and c_val not in ['', 'Н', 'У', 'О']) %}
                                    <td class="mark-cell" data-col="{{ loop.index0 }}">
                                        <input type="text"
                                               name="cell_{{ st.id }}_{{ les.id }}"
                                               class="mark-input {% if locked_cell %}locked-cell{% endif %}"
                                               value="{{ c_val }}"
                                               {% if locked_cell %}readonly data-hard-lock="1"{% endif %}
                                               autocomplete="off"
                                               maxlength="7">
                                    </td>
                                {% endfor %}
                                <td class="stat-cell">{{ student_stats[st.id].avg }}</td>
                                <td class="final-cell">
                                    <input type="text" name="final_period_{{ st.id }}" class="final-input"
                                           value="{{ final_marks.get(st.id, '') }}"
                                           placeholder="{{ student_stats[st.id].suggested }}"
                                           {% if access_mode != 'full' %}readonly{% endif %}
                                           maxlength="4" autocomplete="off">
                                </td>
                            </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>

            <div>
                <button type="submit" class="btn-save">Сохранить журнал</button>
            </div>
        </form>
    {% endif %}
</div>

<div id="gradePickerMenu">
    <div class="picker-title">{% if access_mode == 'full' %}Оценка{% else %}Посещаемость{% endif %}</div>
    {% if access_mode == 'full' %}
        <button type="button" class="picker-btn" onclick="applyPickerGrade('5')">5</button>
        <button type="button" class="picker-btn" onclick="applyPickerGrade('4')">4</button>
        <button type="button" class="picker-btn" onclick="applyPickerGrade('3')">3</button>
        <button type="button" class="picker-btn" onclick="applyPickerGrade('2')">2</button>
        <button type="button" class="picker-btn" onclick="applyPickerGrade('Н')">Н</button>
        <button type="button" class="picker-btn" onclick="applyPickerGrade('.')">Точка (.)</button>
    {% else %}
        <button type="button" class="picker-btn" onclick="applyPickerGrade('Н')">Н (Не был)</button>
        <button type="button" class="picker-btn" onclick="applyPickerGrade('У')">У (Уваж.)</button>
        <button type="button" class="picker-btn" onclick="applyPickerGrade('О')">О (Опоздал)</button>
    {% endif %}
    <button type="button" class="picker-btn btn-clear" onclick="applyPickerGrade('')">Очистить</button>
</div>

<form id="deleteJournalColForm" method="POST" action="" style="display: none;">
    <input type="hidden" name="redirect_to" value="teacher">
    <input type="hidden" name="period_id" value="{{ selected_period }}">
</form>

<script>
    let activeInput = null;
    let quickEditEnabled = false;

    const picker = document.getElementById('gradePickerMenu');
    const toggleBtn = document.getElementById('toggleQuickEditBtn');
    const modeHint = document.getElementById('modeHint');
    const accessMode = "{{ access_mode }}";

    function colorizeGradeInput(el) {
        el.classList.remove('grade-color-5', 'grade-color-4', 'grade-color-3', 'grade-color-2');
        const v = el.value.trim();
        if (!v) return;
        if (v.includes('2')) el.classList.add('grade-color-2');
        else if (v.includes('3')) el.classList.add('grade-color-3');
        else if (v.includes('4')) el.classList.add('grade-color-4');
        else if (v.includes('5')) el.classList.add('grade-color-5');
    }

    function setQuickEditMode(enabled) {
        quickEditEnabled = enabled;
        document.body.classList.toggle('quick-edit-on', enabled);

        if (toggleBtn) {
            toggleBtn.classList.toggle('active', enabled);
            toggleBtn.textContent = enabled
                ? '✓ Быстрое редактирование ВКЛ (выключить)'
                : '✎ Режим быстрого редактирования';
        }
        if (modeHint) {
            modeHint.classList.toggle('editing', enabled);
            modeHint.textContent = enabled
                ? 'Клик по ячейке открывает только окно оценок (клавиатура на телефоне отключена)'
                : 'Обычный ввод с клавиатуры (окошко выбора выключено)';
        }

        document.querySelectorAll('.mark-input').forEach(input => {
            if (input.getAttribute('data-hard-lock') === '1') return;

            if (enabled) {
                input.setAttribute('inputmode', 'none');
                input.setAttribute('readonly', 'readonly');
            } else {
                input.removeAttribute('inputmode');
                input.removeAttribute('readonly');
            }
        });

        if (!enabled) {
            picker.style.display = 'none';
            highlightCol(null);
        }
    }

    if (toggleBtn) {
        toggleBtn.addEventListener('click', () => {
            setQuickEditMode(!quickEditEnabled);
        });
    }

    document.querySelectorAll('.mark-input, .final-input').forEach(inp => {
        colorizeGradeInput(inp);
        inp.addEventListener('input', () => colorizeGradeInput(inp));
    });

    document.querySelectorAll('.mark-input').forEach(input => {
        if (input.getAttribute('data-hard-lock') === '1') return;

        input.addEventListener('click', function(e) {
            activeInput = this;
            highlightCol(this.parentElement.getAttribute('data-col'));

            if (!quickEditEnabled) {
                picker.style.display = 'none';
                return;
            }

            e.stopPropagation();
            this.blur();

            const rect = this.getBoundingClientRect();
            let topPos = rect.bottom + 2;
            let leftPos = rect.left;

            if (leftPos + 125 > window.innerWidth) {
                leftPos = window.innerWidth - 132;
            }
            if (topPos + 240 > window.innerHeight) {
                topPos = Math.max(8, rect.top - 235);
            }

            picker.style.top = topPos + 'px';
            picker.style.left = leftPos + 'px';
            picker.style.display = 'block';
        });

        input.addEventListener('focus', function() {
            activeInput = this;
            highlightCol(this.parentElement.getAttribute('data-col'));
            if (quickEditEnabled) {
                this.blur();
            }
        });
    });

    function applyPickerGrade(val) {
        if (!activeInput || !quickEditEnabled) return;

        let current = activeInput.value.trim();
        if (val === '') {
            activeInput.value = '';
        } else if (val === '.' || accessMode !== 'full') {
            activeInput.value = val;
        } else {
            if (current && !current.includes('/') && current !== '.') {
                activeInput.value = current + '/' + val;
            } else {
                activeInput.value = val;
            }
        }
        picker.style.display = 'none';
        colorizeGradeInput(activeInput);
    }

    function highlightCol(colIdx) {
        document.querySelectorAll('.col-highlight').forEach(el => el.classList.remove('col-highlight'));
        if (colIdx !== null && colIdx !== undefined) {
            document.querySelectorAll(`[data-col="${colIdx}"]`).forEach(el => el.classList.add('col-highlight'));
        }
    }

    document.addEventListener('click', function(e) {
        if (!picker.contains(e.target) && !e.target.classList.contains('mark-input')) {
            picker.style.display = 'none';
            highlightCol(null);
        }
    });

    function deleteWorkFromJournal(lesId) {
        if (confirm("Вы точно хотите удалить эту проверочную колонку из журнала?")) {
            const f = document.getElementById('deleteJournalColForm');
            f.action = '/lesson/delete/' + lesId;
            f.submit();
        }
    }
</script>
</body>
</html>
