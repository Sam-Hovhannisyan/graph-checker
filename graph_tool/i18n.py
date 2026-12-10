"""Interface translations: Armenian, Russian and English."""

from pathlib import Path

DEFAULT = "hy"
LANGUAGES = {"hy": "Հայերեն", "ru": "Русский", "en": "English"}
PREFERENCE_FILE = Path.home() / ".graph-checker-language"

MESSAGES = {
    "hy": {
        "app_title": "Գրաֆի վերլուծություն",
        "language": "Լեզու",
        "fullscreen": "Լիաէկրան · F11",
        "exit_fullscreen": "Ելք · Esc",
        "open_json": "Բացել JSON…",
        "examples": "Օրինակներ",
        "save_report": "Պահել զեկույցը…",
        "new_json": "Նոր JSON",
        "check": "Ստուգել",
        "save": "Պահպանել",
        "save_as": "Պահպանել որպես…",
        "structure_hint": 'Կառուցվածք՝ {"vertices": [...], "edges": [[u, v], ...]}',
        "step_button": "BFS · հաջորդ քայլ",
        "finish_steps": "Ավարտել դիտումը",
        "tab_result": "Արդյունք",
        "tab_algorithm": "Ալգորիթմ",
        "tab_json": "JSON",
        "metric_vertices": "Գագաթներ",
        "metric_edges": "Կողեր",
        "metric_components": "Բաղադրիչներ",
        "metric_tree": "Ծառ",
        "metric_bipartite": "Երկկողմանի",
        "yes": "Այո",
        "no": "Ոչ",
        "json_changed": "JSON-ը փոխվել է․ նորից ստուգեք։",
        "step_legend": "Քայլ {step}/{total} · Գագաթ {vertex} · Գույն {color}",
        "unsaved_title": "Չպահպանված փոփոխություններ",
        "unsaved_question": "Պահպանե՞լ JSON ֆայլի փոփոխությունները։",
        "choose_file_title": "Ընտրեք գրաֆի ֆայլը",
        "all_files": "Բոլոր ֆայլերը",
        "save_json_title": "Պահպանել JSON ֆայլը",
        "save_error": "Պահպանման սխալ",
        "error_prefix": "Սխալ․ {message}",
        "untitled": "Նոր JSON",
        "welcome_title": "Սկսեք գրաֆի վերլուծությունը",
        "welcome_hint": "Բացեք JSON ֆայլ կամ ընտրեք օրինակներ",
        "welcome_text": (
            "Բարի գալուստ գրաֆի վերլուծություն։\n\n"
            "Սկսելու համար բացեք JSON ֆայլ կամ ընտրեք պատրաստի օրինակներ։\n\n"
            "Արդյունք ներդիրում կտեսնեք գրաֆի հատկությունները, իսկ փոքր գրաֆների "
            "համար՝ նաև գծապատկերը։"
        ),
        "welcome_edit_text": (
            "Բարի գալուստ գրաֆի վերլուծություն։\n\n"
            "Խմբագրեք JSON ներդիրի բովանդակությունը և սեղմեք «Ստուգել»։"
        ),
        "demo_tree": "Ճյուղավորվող ծառ",
        "demo_even": "Զույգ ցիկլ",
        "demo_odd": "Կենտ ցիկլ",
        "demo_triangle": "Եռանկյուն և մեկուսացված գագաթ",
        "demo_forest": "Անտառ",
        "demo_empty": "Դատարկ գրաֆ",
        "demo_invalid": "Անվավեր կող",
        "method": (
            "Լայնությամբ շրջանցում (BFS)\n\n"
            "Յուրաքանչյուր չայցելված գագաթից սկսվում է նոր բաղադրիչի շրջանցումը։ "
            "Հերթից վերցված գագաթի չայցելված հարևանները ստանում են հակառակ գույնը։\n\n"
            "Երկկողմանիություն\n"
            "Եթե յուրաքանչյուր կող կապում է տարբեր գույների գագաթներ, գույները տալիս են A և B կողմերը։ "
            "Նույն գույնի հարևանների դեպքում նրանցից մինչև ընդհանուր նախնին տանող ուղիները և "
            "նրանց միացնող կողը կազմում են կենտ ցիկլ։\n\n"
            "Ծառայնություն\n"
            "Ոչ դատարկ պարզ չկողմնորոշված գրաֆը ծառ է, եթե այն կապակցված է և |E| = |V| − 1։\n\n"
            "Բարդություն\n"
            "Հարևանության ցուցակներով շրջանցման ժամանակը O(|V| + |E|) է։"
        ),
        "err_duplicate_key": "JSON-ի կրկնվող դաշտ՝ {field}։",
        "err_object": "Սպասվում է JSON օբյեկտ՝ vertices և edges դաշտերով։",
        "err_lists": "vertices և edges դաշտերը պետք է ցուցակներ լինեն։",
        "err_vertex": "Գագաթ {index}․ նշեք ամբողջ թիվ կամ ոչ դատարկ անուն։",
        "err_vertex_duplicate": "Գագաթ {index}․ այդ գագաթն արդեն նշված է։",
        "err_edge_pair": "Կող {index}․ սպասվում է երկու գագաթից կազմված զույգ։",
        "err_edge_unknown": "Կող {index}․ երկու ծայրերն էլ պետք է նշված լինեն vertices ցուցակում։",
        "err_edge_loop": "Կող {index}․ պարզ գրաֆում օղակ չի թույլատրվում։",
        "err_edge_duplicate": "Կող {index}․ այդ չկողմնորոշված կողն արդեն նշված է։",
        "err_json": "Անվավեր JSON՝ տող {line}, սյուն {column}։",
        "err_encoding": "Ֆայլի կոդավորումը պետք է լինի UTF-8։",
        "err_read": "Չհաջողվեց կարդալ ֆայլը՝ {detail}։",
        "err_depth": "JSON տվյալները չափազանց խորը ներդրված են։",
        "is_tree": "Գրաֆը ծառ է։",
        "not_tree": "Գրաֆը ծառ չէ։",
        "is_bipartite": "Գրաֆը երկկողմանի է։",
        "not_bipartite": "Գրաֆը երկկողմանի չէ։",
        "counts": "Գագաթներ՝ {vertices} · Կողեր՝ {edges} · Կապակցված բաղադրիչներ՝ {components}",
        "empty_not_tree": "Դատարկ գրաֆը ծառ չէ։",
        "disconnected": "Ծառը պետք է լինի կապակցված։ Այս գրաֆը կապակցված չէ։",
        "has_cycle": "Կապակցված գրաֆը ցիկլ է պարունակում։",
        "odd_cycle": "Կենտ ցիկլ ({length} կող)՝ {route}",
        "legend_odd": "Կարմիր կողեր՝ կենտ ցիկլ",
        "legend_sides": "Կանաչ՝ A կողմ   ·   Շագանակագույն՝ B կողմ",
        "diagram_empty": "Դատարկ գրաֆ",
        "diagram_limit": "Գծապատկերը հասանելի է մինչև {limit} գագաթի համար։",
        "diagram_label": "Գրաֆի գծապատկեր",
        "html_lang": "hy",
        "cli_description": "Ստուգում է JSON ֆայլում տրված պարզ չկողմնորոշված գրաֆը։",
        "cli_file_help": "Գրաֆը նկարագրող JSON ֆայլի ուղին",
        "cli_gui_help": "Բացել գրաֆիկական միջերեսը",
        "cli_lang_help": "Ինտերֆեյսի լեզուն՝ hy, ru կամ en",
        "tk_missing": "Գրաֆիկական միջերեսը պահանջում է Python-ի Tkinter մոդուլը։",
        "gui_open_failed": "Չհաջողվեց բացել գրաֆիկական պատուհանը՝ {detail}",
    },
    "ru": {
        "app_title": "Анализ графа",
        "language": "Язык",
        "fullscreen": "Во весь экран · F11",
        "exit_fullscreen": "Выход · Esc",
        "open_json": "Открыть JSON…",
        "examples": "Примеры",
        "save_report": "Сохранить отчёт…",
        "new_json": "Новый JSON",
        "check": "Проверить",
        "save": "Сохранить",
        "save_as": "Сохранить как…",
        "structure_hint": 'Структура: {"vertices": [...], "edges": [[u, v], ...]}',
        "step_button": "BFS · следующий шаг",
        "finish_steps": "Завершить просмотр",
        "tab_result": "Результат",
        "tab_algorithm": "Алгоритм",
        "tab_json": "JSON",
        "metric_vertices": "Вершины",
        "metric_edges": "Рёбра",
        "metric_components": "Компоненты",
        "metric_tree": "Дерево",
        "metric_bipartite": "Двудольный",
        "yes": "Да",
        "no": "Нет",
        "json_changed": "JSON изменён. Проверьте снова.",
        "step_legend": "Шаг {step}/{total} · Вершина {vertex} · Цвет {color}",
        "unsaved_title": "Несохранённые изменения",
        "unsaved_question": "Сохранить изменения в JSON-файле?",
        "choose_file_title": "Выберите файл графа",
        "all_files": "Все файлы",
        "save_json_title": "Сохранить JSON-файл",
        "save_error": "Ошибка сохранения",
        "error_prefix": "Ошибка: {message}",
        "untitled": "Новый JSON",
        "welcome_title": "Начните анализ графа",
        "welcome_hint": "Откройте JSON-файл или выберите пример",
        "welcome_text": (
            "Добро пожаловать в программу анализа графов.\n\n"
            "Чтобы начать, откройте JSON-файл или выберите готовый пример.\n\n"
            "На вкладке «Результат» появятся свойства графа, а для небольших графов "
            "ещё и схема."
        ),
        "welcome_edit_text": (
            "Добро пожаловать в программу анализа графов.\n\n"
            "Отредактируйте содержимое вкладки JSON и нажмите «Проверить»."
        ),
        "demo_tree": "Ветвящееся дерево",
        "demo_even": "Чётный цикл",
        "demo_odd": "Нечётный цикл",
        "demo_triangle": "Треугольник и изолированная вершина",
        "demo_forest": "Лес",
        "demo_empty": "Пустой граф",
        "demo_invalid": "Недопустимое ребро",
        "method": (
            "Обход в ширину (BFS)\n\n"
            "Из каждой непосещённой вершины начинается обход новой компоненты. "
            "Непосещённые соседи вершины, взятой из очереди, получают противоположный цвет.\n\n"
            "Двудольность\n"
            "Если каждое ребро соединяет вершины разных цветов, цвета задают доли A и B. "
            "Если у соседей одинаковый цвет, пути от них до общего предка вместе с соединяющим их "
            "ребром образуют цикл нечётной длины.\n\n"
            "Дерево\n"
            "Непустой простой неориентированный граф является деревом, если он связен и |E| = |V| − 1.\n\n"
            "Сложность\n"
            "Обход со списками смежности выполняется за время O(|V| + |E|)."
        ),
        "err_duplicate_key": "Повторяющееся поле JSON: {field}.",
        "err_object": "Ожидается JSON-объект с полями vertices и edges.",
        "err_lists": "Поля vertices и edges должны быть списками.",
        "err_vertex": "Вершина {index}: укажите целое число или непустое имя.",
        "err_vertex_duplicate": "Вершина {index}: эта вершина уже указана.",
        "err_edge_pair": "Ребро {index}: ожидается пара из двух вершин.",
        "err_edge_unknown": "Ребро {index}: оба конца должны быть указаны в списке vertices.",
        "err_edge_loop": "Ребро {index}: петли в простом графе не допускаются.",
        "err_edge_duplicate": "Ребро {index}: это неориентированное ребро уже указано.",
        "err_json": "Недопустимый JSON: строка {line}, столбец {column}.",
        "err_encoding": "Кодировка файла должна быть UTF-8.",
        "err_read": "Не удалось прочитать файл: {detail}.",
        "err_depth": "Данные JSON слишком глубоко вложены.",
        "is_tree": "Граф является деревом.",
        "not_tree": "Граф не является деревом.",
        "is_bipartite": "Граф двудольный.",
        "not_bipartite": "Граф не двудольный.",
        "counts": "Вершин: {vertices} · Рёбер: {edges} · Компонент связности: {components}",
        "empty_not_tree": "Пустой граф не является деревом.",
        "disconnected": "Дерево должно быть связным. Этот граф не связен.",
        "has_cycle": "Связный граф содержит цикл.",
        "odd_cycle": "Нечётный цикл ({length} рёбер): {route}",
        "legend_odd": "Красные рёбра: нечётный цикл",
        "legend_sides": "Зелёный: доля A   ·   Коричневый: доля B",
        "diagram_empty": "Пустой граф",
        "diagram_limit": "Схема доступна для графов до {limit} вершин.",
        "diagram_label": "Схема графа",
        "html_lang": "ru",
        "cli_description": "Проверяет простой неориентированный граф из JSON-файла.",
        "cli_file_help": "Путь к JSON-файлу с описанием графа",
        "cli_gui_help": "Открыть графический интерфейс",
        "cli_lang_help": "Язык интерфейса: hy, ru или en",
        "tk_missing": "Для графического интерфейса требуется модуль Tkinter для Python.",
        "gui_open_failed": "Не удалось открыть графическое окно: {detail}",
    },
    "en": {
        "app_title": "Graph Analysis",
        "language": "Language",
        "fullscreen": "Fullscreen · F11",
        "exit_fullscreen": "Exit · Esc",
        "open_json": "Open JSON…",
        "examples": "Examples",
        "save_report": "Save report…",
        "new_json": "New JSON",
        "check": "Check",
        "save": "Save",
        "save_as": "Save as…",
        "structure_hint": 'Structure: {"vertices": [...], "edges": [[u, v], ...]}',
        "step_button": "BFS · next step",
        "finish_steps": "Finish stepping",
        "tab_result": "Result",
        "tab_algorithm": "Algorithm",
        "tab_json": "JSON",
        "metric_vertices": "Vertices",
        "metric_edges": "Edges",
        "metric_components": "Components",
        "metric_tree": "Tree",
        "metric_bipartite": "Bipartite",
        "yes": "Yes",
        "no": "No",
        "json_changed": "JSON has changed. Check it again.",
        "step_legend": "Step {step}/{total} · Vertex {vertex} · Color {color}",
        "unsaved_title": "Unsaved changes",
        "unsaved_question": "Save the changes to the JSON file?",
        "choose_file_title": "Choose a graph file",
        "all_files": "All files",
        "save_json_title": "Save JSON file",
        "save_error": "Save error",
        "error_prefix": "Error: {message}",
        "untitled": "New JSON",
        "welcome_title": "Start analysing a graph",
        "welcome_hint": "Open a JSON file or choose an example",
        "welcome_text": (
            "Welcome to the graph analyser.\n\n"
            "To begin, open a JSON file or choose a ready-made example.\n\n"
            "The Result tab shows the graph's properties and, for small graphs, "
            "a diagram."
        ),
        "welcome_edit_text": (
            "Welcome to the graph analyser.\n\n"
            "Edit the contents of the JSON tab and press \"Check\"."
        ),
        "demo_tree": "Branching tree",
        "demo_even": "Even cycle",
        "demo_odd": "Odd cycle",
        "demo_triangle": "Triangle and an isolated vertex",
        "demo_forest": "Forest",
        "demo_empty": "Empty graph",
        "demo_invalid": "Invalid edge",
        "method": (
            "Breadth-first search (BFS)\n\n"
            "A traversal of a new component starts from every unvisited vertex. "
            "Unvisited neighbours of the vertex taken from the queue get the opposite color.\n\n"
            "Bipartiteness\n"
            "If every edge joins vertices of different colors, the colors give sides A and B. "
            "If two neighbours share a color, the paths from them to their common ancestor "
            "together with the edge joining them form an odd cycle.\n\n"
            "Trees\n"
            "A non-empty simple undirected graph is a tree if it is connected and |E| = |V| − 1.\n\n"
            "Complexity\n"
            "Traversal with adjacency lists runs in O(|V| + |E|) time."
        ),
        "err_duplicate_key": "Duplicate JSON field: {field}.",
        "err_object": "Expected a JSON object with the fields vertices and edges.",
        "err_lists": "The vertices and edges fields must be lists.",
        "err_vertex": "Vertex {index}: use an integer or a non-empty name.",
        "err_vertex_duplicate": "Vertex {index}: this vertex is already listed.",
        "err_edge_pair": "Edge {index}: expected a pair of two vertices.",
        "err_edge_unknown": "Edge {index}: both endpoints must be listed in vertices.",
        "err_edge_loop": "Edge {index}: loops are not allowed in a simple graph.",
        "err_edge_duplicate": "Edge {index}: this undirected edge is already listed.",
        "err_json": "Invalid JSON: line {line}, column {column}.",
        "err_encoding": "The file must be encoded as UTF-8.",
        "err_read": "Could not read the file: {detail}.",
        "err_depth": "The JSON data is nested too deeply.",
        "is_tree": "The graph is a tree.",
        "not_tree": "The graph is not a tree.",
        "is_bipartite": "The graph is bipartite.",
        "not_bipartite": "The graph is not bipartite.",
        "counts": "Vertices: {vertices} · Edges: {edges} · Connected components: {components}",
        "empty_not_tree": "An empty graph is not a tree.",
        "disconnected": "A tree must be connected. This graph is not connected.",
        "has_cycle": "The connected graph contains a cycle.",
        "odd_cycle": "Odd cycle ({length} edges): {route}",
        "legend_odd": "Red edges: odd cycle",
        "legend_sides": "Green: side A   ·   Brown: side B",
        "diagram_empty": "Empty graph",
        "diagram_limit": "The diagram is available for up to {limit} vertices.",
        "diagram_label": "Graph diagram",
        "html_lang": "en",
        "cli_description": "Checks a simple undirected graph given in a JSON file.",
        "cli_file_help": "Path to the JSON file describing the graph",
        "cli_gui_help": "Open the graphical interface",
        "cli_lang_help": "Interface language: hy, ru or en",
        "tk_missing": "The graphical interface requires Python's Tkinter module.",
        "gui_open_failed": "Could not open the graphical window: {detail}",
    },
}

_language = DEFAULT


def language():
    return _language


def set_language(code):
    global _language
    if code not in MESSAGES:
        raise ValueError(f"Unsupported language: {code!r}")
    _language = code


def t(key, **params):
    text = MESSAGES[_language][key]
    return text.format(**params) if params else text


class LocalizedError(ValueError):
    """Error whose text is translated when it is displayed, not when raised."""

    def __init__(self, key, **params):
        super().__init__(key)
        self.key = key
        self.params = params

    def __str__(self):
        return t(self.key, **self.params)


def load_preference():
    try:
        code = PREFERENCE_FILE.read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return code if code in MESSAGES else None


def save_preference(code):
    try:
        PREFERENCE_FILE.write_text(code, encoding="utf-8")
    except OSError:
        pass
