@echo off
rem ============================================================
rem  create_project_structure.bat
rem  Создаёт модульную структуру проекта «sales_support_app»
rem  (директории + базовые __init__.py и README)
rem ============================================================

setlocal EnableDelayedExpansion

rem ---------- Основная папка ----------
set PROJECT_ROOT=CRM
if exist "%PROJECT_ROOT%" (
    echo Папка %PROJECT_ROOT% уже существует. Выходим.
    goto :eof
)

echo Создаём корневой каталог %PROJECT_ROOT%
mkdir "%PROJECT_ROOT%"
cd "%PROJECT_ROOT%"

rem ---------- src ----------
mkdir src
pushd src

    rem ----- packages -----
    for %%D in (config domain infrastructure services ui utils tests resources) do (
        mkdir "%%D"
    )

    rem --- config ---
    pushd config
        echo # Config manager > README.md
        type NUL > __init__.py
        type NUL > config_manager.py
    popd

    rem --- domain ---
    pushd domain
        echo # Domain models > README.md
        type NUL > __init__.py
        type NUL > models.py
        type NUL > enums.py
    popd

    rem --- infrastructure ---
    pushd infrastructure
        echo # Infrastructure (IO, utils) > README.md
        type NUL > __init__.py
        type NUL > json_repository.py
        type NUL > backup_util.py
        type NUL > file_io.py
    popd

    rem --- services ---
    pushd services
        echo # Business‑logic services > README.md
        type NUL > __init__.py
        type NUL > client_service.py
        type NUL > communication_service.py
        type NUL > commitment_service.py
        type NUL > merge_service.py
        type NUL > backup_service.py
    popd

    rem --- ui ---
    pushd ui
        echo # UI layer (windows, dialogs) > README.md
        type NUL > __init__.py
        type NUL > main_window.py
        type NUL > client_selector.py
        type NUL > communication_editor.py
        type NUL > commitment_view.py

        rem ----- dialogs sub‑package -----
        mkdir dialogs
        pushd dialogs
            type NUL > __init__.py
            type NUL > import_merge_dialog.py
            type NUL > backup_dialog.py
            type NUL > error_dialog.py
        popd
    popd

    rem --- utils ---
    pushd utils
        echo # Helper utilities > README.md
        type NUL > __init__.py
        type NUL > logger.py
        type NUL > date_helper.py
    popd

    rem --- tests ---
    pushd tests
        mkdir unit integration
        for %%S in (unit integration) do (
            pushd %%S
                type NUL > __init__.py
            popd
        )
        echo # Unit & integration tests > README.md
    popd

    rem --- resources ---
    pushd resources
        mkdir icons
        type NUL > user_guide.pdf
        echo # Resources (icons, docs) > README.md
    popd

popd  rem <-- src

rem ---------- корневые файлы ----------
echo # Sales Support Application > README.md
type NUL > .gitignore
type NUL > pyproject.toml
type NUL > requirements.txt

echo Структура проекта успешно создана в %cd%
endlocal
