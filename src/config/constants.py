"""
Constantes do Sistema
===================

Este módulo contém as constantes utilizadas pelo sistema.
"""

# Informações do Sistema
APP_NAME = "Mednizer"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Guilherme"
APP_DESCRIPTION = "Sistema de Gerenciamento de Medicamentos"

# Tipos de Documentos
DOCUMENT_TYPES = {
    'pdf': 'application/pdf',
    'image': 'image/*',
    'text': 'text/plain'
}

# Extensões de Arquivo
FILE_EXTENSIONS = {
    'pdf': ['.pdf'],
    'image': ['.png', '.jpg', '.jpeg', '.bmp', '.tiff'],
    'text': ['.txt', '.doc', '.docx']
}

# Status de Processamento
PROCESSING_STATUS = {
    'pending': 'Pendente',
    'processing': 'Processando',
    'completed': 'Concluído',
    'error': 'Erro',
    'cancelled': 'Cancelado'
}

# Tipos de Exportação
EXPORT_TYPES = {
    'csv': 'text/csv',
    'json': 'application/json',
    'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
}

# Mensagens do Sistema
SYSTEM_MESSAGES = {
    'success': 'Operação realizada com sucesso!',
    'error': 'Erro ao executar operação.',
    'warning': 'Atenção!',
    'info': 'Informação:',
    'loading': 'Carregando...',
    'processing': 'Processando...',
    'completed': 'Concluído!',
    'cancelled': 'Operação cancelada.'
}

# Códigos de Erro
ERROR_CODES = {
    'file_not_found': 'Arquivo não encontrado.',
    'invalid_format': 'Formato de arquivo inválido.',
    'permission_denied': 'Permissão negada.',
    'connection_error': 'Erro de conexão.',
    'timeout': 'Tempo limite excedido.',
    'invalid_data': 'Dados inválidos.',
    'database_error': 'Erro no banco de dados.',
    'ocr_error': 'Erro no reconhecimento de texto.',
    'serial_error': 'Erro na comunicação serial.'
}

# Configurações Padrão
DEFAULT_CONFIG = {
    'serial': {
        'port': '',
        'baud_rate': '9600',
        'timeout': 5
    },
    'ocr': {
        'language': 'por',
        'confidence_threshold': 0.7
    },
    'export': {
        'format': 'csv',
        'encoding': 'utf-8'
    }
}

# Níveis de Log
LOG_LEVELS = {
    'debug': 'DEBUG',
    'info': 'INFO',
    'warning': 'WARNING',
    'error': 'ERROR',
    'critical': 'CRITICAL'
}

# Configurações Serial
SERIAL_CONFIG = {
    'timeout': 5,
    'write_timeout': 5,
    'inter_byte_timeout': 0.1
}

# Configurações OCR
OCR_CONFIG = {
    'confidence_threshold': 0.7,
    'timeout': 30,
    'max_retries': 3
}

# Configurações PDF
PDF_CONFIG = {
    'max_pages': 100,
    'dpi': 300,
    'format': 'PNG'
}

# Configurações de Imagem
IMAGE_CONFIG = {
    'max_size': (1920, 1080),
    'supported_formats': ['.png', '.jpg', '.jpeg', '.bmp', '.tiff'],
    'compression_quality': 85
}

# Palavras-chave de Medicamentos
MEDICINE_KEYWORDS = [
    'abacavir', 'abiraterona', 'acetaminofeno', 'acetato de tocoferol', 'acetato de zinco', 'aciclovir', 'ácido ascórbico', 'ácido azelaico', 'ácido fólico', 'ácido fusídico', 'ácido glicólico',
    'ácido pantotênico', 'ácido salicílico', 'ácido zoledrônico', 'acitretina', 'adapaleno', 'adrenalina', 'água', 'álcool', 'alendronato', 'alfacalcidol', 'alfentanila', 'alprazolam', 'amiodarona',
    'amitriptilina', 'amlodipina', 'amoxicilina', 'anastrozol', 'andrógeno', 'aripiprazol', 'asenapina', 'aspirina', 'atazanavir', 'atenolol', 'atomoxetina', 'atorvastatina', 'azitromicina', 'bacitracina',
    'baclofeno', 'benazepril', 'benzatropina', 'benzidamina', 'benzocaína', 'betacaroteno', 'betahistina', 'betametasona', 'bezafibrato', 'bicalutamida', 'bicarbonato de potássio', 'bimatoprosta', 'biotina',
    'biperideno', 'bisoprolol', 'boldenona', 'borato de alumínio', 'borato de sódio', 'borato', 'bromazepam', 'brometo de ipratrópio', 'bromidrato de fenoterol', 'bromocriptina', 'bromoprida', 'budesonida',
    'bumetanida', 'bupivacaína', 'bupropiona', 'buspirona', 'butenafina', 'cabergolina', 'calcitonina', 'calcitriol', 'canagliflozina', 'candesartana', 'captopril', 'carbamazepina', 'carbonato de cálcio',
    'carbonato de ferro', 'carbonato de magnésio', 'carbonato', 'carisoprodol', 'carvedilol', 'cefalexina', 'ceftriaxona', 'celecoxibe', 'cetoconazol', 'cetoprofeno', 'cianocobalamina', 'ciclobenzaprina',
    'ciclopirox', 'ciclosporina', 'cinarizina', 'ciprofloxacino', 'ciproterona', 'citalopram', 'citrato de cálcio', 'citrato', 'claritromicina', 'clomifeno', 'clomipramina', 'clonazepam', 'clonidina',
    'clopidogrel', 'cloprostenol', 'clorazepato', 'cloreto de cetilpiridínio', 'cloreto de cromo', 'cloreto de flúor', 'cloreto de potássio', 'cloreto de sódio', 'cloridrato de benzidamina',
    'cloridrato de fenilefrina', 'cloridrato de fexofenadina', 'cloridrato de piridoxina', 'cloridrato de pseudoefedrina', 'clormadinona', 'clorpromazina', 'clortalidona',
    'clotrimazol', 'clozapina', 'codeína', 'colecalciferol', 'colesevelam', 'colutório', 'dapagliflozina', 'darunavir', 'denosumabe', 'desipramina', 'desloratadina', 'desogestrel', 'desvenlafaxina',
    'dexametasona', 'dexmedetomidina', 'dexpantenol', 'dextroanfetamina', 'diazepam', 'dibucaina', 'diclofenaco', 'dicloridrato de cetirizina', 'difenidramina', 'digoxina', 'diltiazem', 'dimenidrinato',
    'dipirona', 'dipirona monoidratada', 'dobutamina', 'domperidona', 'donepezila', 'dopamina', 'doramectina', 'dorflex', 'dostinex', 'doxazosina', 'doxiciclina', 'doxorrubicina', 'dronedarona', 'droperidol', 'drospirenona', 'dulaglutida',
    'duloxetina', 'dutasterida', 'efavirenz', 'empagliflozina', 'enalapril', 'entecavir', 'enzalutamida', 'ergotamina', 'eritromicina', 'escitalopram', 'escopolamina', 'esomeprazol', 'espironolactona',
    'estanozolol', 'estradiol', 'estrogênio', 'estrógeno', 'etilestradiol', 'etinilestradiol', 'etoricoxibe', 'etravirina', 'exemestano', 'exenatida', 'ezetimiba', 'felodipina', 'fenilefrina', 'fenitoína',
    'fenobarbital', 'fenofibrato', 'fentanila', 'fexofenadina', 'fibrato', 'finasterida', 'flecainida', 'fluconazol', 'fludrocortisona', 'flunarizina', 'flunitrazepam', 'fluoreto de estanho', 'fluoreto de sódio',
    'fluoxetina', 'flutamida', 'fluticasona', 'fluvastatina', 'follitropina', 'fosfato de clindamicina', 'fosfato de neomicina', 'fosfato de potássio', 'fosfato', 'fosinopril', 'fulvestranto', 'fumarato ferroso',
    'furosemida', 'gabapentina', 'galantamina', 'gemfibrozil', 'gentamicina', 'gestodeno', 'glibenclamida', 'glicerina', 'glimepirida', 'gluconato de ferro', 'gluconato ferroso', 'gluconato',
    'gonadotrofina coriônica', 'goserrelina', 'granisetrona', 'haloperidol', 'hidralazina', 'hidroclorotiazida', 'hidrocortisona', 'hidrogenocarbonato', 'hidroquinona', 'hidróxido de sódio',
    'hormônio do crescimento', 'ibandronato', 'ibuprofeno', 'imipramina', 'imiquimode', 'indapamida', 'insulina aspart', 'insulina degludeca', 'insulina detemir', 'insulina glargina', 'insulina glulisina',
    'insulina Lente', 'insulina lispro', 'insulina NPH', 'insulina regular', 'insulina Ultra Lente', 'insulina', 'iodeto de ferro', 'iodeto de potássio', 'iodeto de sódio', 'irbesartana', 'isoproterenol',
    'isotretinoína', 'itraconazol', 'ivermectina', 'labetalol', 'lactato', 'lamivudina', 'lamotrigina', 'lansoprazol', 'latanoprosta', 'leflunomida', 'lercanidipina', 'letrozol',
    'leuprorrelina', 'levetiracetam', 'levofloxacino', 'levoitiroxina', 'levomepromazina', 'levonorgestrel', 'levotiroxina', 'lidocaína', 'linagliptina', 'linestrenol', 'liraglutida', 'lisdexanfetamina',
    'lisinopril', 'lopinavir', 'loratadina', 'lorazepam', 'losartana', 'loção', 'lurasidona', 'maleato de dimetindeno', 'maleato', 'mazindol', 'meclizina', 'medroxiprogesterona', 'melanina', 'melatonina',
    'meloxicam', 'memantina', 'menotropina', 'meperidina', 'mesalazina', 'mesilato', 'metformina', 'metilfenidato', 'metilprednisolona', 'metiltestosterona', 'metoclopramida', 'metoprolol', 'metoxamina',
    'metronidazol', 'miconazol', 'midazolam', 'miglitol', 'milnaciprano', 'milrinona', 'minoxidil', 'mirtazapina', 'modafinila', 'montelucaste', 'morfina', 'multivitamínico', 'mupirocina', 'nandrolona',
    'naproxeno', 'naratriptana', 'nateglinida', 'nebivolol', 'neossulfamida', 'nesiritida', 'nicotinamida', 'nifedipina', 'nimesulida', 'nitazoxanida', 'nitrendipina', 'nitroglicerina', 'nitroprussiato',
    'nomegestrol', 'noradrenalina', 'norelgestromina', 'noretisterona', 'nortriptilina', 'olanzapina', 'óleo', 'olmesartana', 'omeprazol', 'ondansetrona', 'orlistat', 'orotato', 'oxandrolona', 'oxazepam',
    'oxcarbazepina', 'oxicodona', 'óxido de cromo', 'óxido de ferro', 'óxido de manganês', 'óxido de zinco', 'oximetazolina', 'paliperidona', 'pantenol', 'pantoprazol', 'paracetamol', 'parlodel', 'paroxetina',
    'perfenazina', 'perindopril', 'peróxido de benzoíla', 'petidina', 'pioglitazona', 'piridoxina', 'piroxicam', 'pitavastatina', 'polidocanol', 'polietilenoglicol', 'polivitamínico', 'pravastatina',
    'prazosina', 'prednisona', 'pregabalina', 'prilocaína', 'primidona', 'primobolan', 'procaína', 'progestágeno', 'progesterona', 'prometazina', 'propafenona', 'propilenoglicol', 'propionato', 'propofol',
    'propranolol', 'quetamina', 'quetiapina', 'raloxifeno', 'raltegravir', 'ramelteon', 'ramipril', 'ranitidina', 'remifentanila', 'repaglinida', 'riboflavina', 'risedronato', 'risperidona', 'ritonavir',
    'rituximabe', 'rivastigmina', 'rizatriptana', 'ropivacaína', 'rosiglitazona', 'rosuvastatina', 'salbutamol', 'salmeterol', 'saxagliptina', 'selegilina', 'semaglutida', 'sertralina', 'sibutramina',
    'sinvastatina', 'sitagliptina', 'solução', 'sorbitol', 'sotalol', 'spironolactona', 'stavudina', 'sufentanila', 'sulfadiazina de prata', 'sulfametoxazol', 'sulfato de cobre', 'sulfato de ferro',
    'sulfato de magnésio', 'sulfato de manganês', 'sulfato de polimixina B', 'sulfato de salbutamol', 'sulfato de zinco', 'sulfato ferroso', 'sulfato', 'sulfeto de selênio', 'sulpirida', 'sumatriptana',
    'tacrolimo', 'tadalafila', 'tamoxifeno', 'tamsulosina', 'telmisartana', 'temazepam', 'tenofovir', 'teofilina', 'terazosina', 'terbinafina', 'terbutalina', 'teriparatida', 'testosterona em gel',
    'testosterona injetável', 'testosterona', 'tetracaína', 'tetraciclina', 'tiamina', 'tibolona', 'tioconazol', 'tiotrópio', 'tizanidina', 'tocoferol', 'tolbutamida', 'tolcapona', 'tolterodina',
    'topiramato', 'tramadol', 'trazodona', 'trembolona', 'tretinoína', 'trieste', 'trifluoperazina', 'trihexifenidilo', 'trimetoprima', 'triptorrelina', 'tris', 'trometamol', 'unguento', 'valaciclovir',
    'valerato', 'valproato', 'valsartana', 'venlafaxina', 'verapami', 'verapamil', 'vitamina B1', 'vitamina B12', 'vitamina B2', 'vitamina B3', 'vitamina B6', 'vitamina C', 'vitamina D', 'vitamina D3',
    'vitamina E', 'voriconazol', 'warfarina', 'zalcitabina', 'zaleplon', 'zidovudina', 'ziprasidona', 'zoledronato', 'zolmitriptana', 'zolpidem', 'zopiclona'
]

# Palavras-chave de Medidas
MEDIDA_KEYWORDS = ["g", "mg", "mmg", "mcg", "L", "ml", "mml", "u"]

# Comandos G-code
GCODE_COMMANDS = {
    'calibrate': 'G28',
    'cancel': 'M112',
    'move_rapid': 'G0',
    'move_linear': 'G1',
    'set_speed': 'F',
    'set_position': 'G92',
    'get_position': 'M114',
    'get_temperature': 'M105',
    'set_temperature': 'M104',
    'set_fan': 'M106',
    'emergency_stop': 'M112'
}

# Taxas de Baud
BAUD_RATES = ['300', '1200', '2400', '4800', '9600', '19200',
              '38400', '57600', '74880', '115200', '230400', '250000', '500000']

# Configurações de fonte padrão
DEFAULT_FONT = 'Arial'
DEFAULT_FONT_SIZE = 12 