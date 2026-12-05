"""
Conteúdo estático do site.

Para adicionar, remover ou editar um curso, basta alterar a lista CURSOS abaixo.
Nenhum banco de dados é necessário.
"""

ESCOLA = {
    "nome": "Byte Escola de TI",
    "slogan": "Aprenda tecnologia fazendo projetos de verdade.",
    "email": "contato@byteescola.com.br",
    "whatsapp": "5511999999999",  # só números, com DDI e DDD
    "telefone": "(11) 99999-9999",
    "endereco": "Av. Paulista, 1000 — São Paulo/SP",
    "instagram": "https://instagram.com/",
    "linkedin": "https://linkedin.com/",
}

CATEGORIAS = {
    "programacao": "Programação",
    "dados": "Dados & IA",
    "infra": "Infra & Cloud",
    "seguranca": "Segurança",
    "design": "Design & Produto",
}

CURSOS = [
    {
        "slug": "python-do-zero",
        "titulo": "Python do Zero ao Profissional",
        "categoria": "programacao",
        "nivel": "Iniciante",
        "carga_horaria": 60,
        "modalidade": "Online ao vivo",
        "preco": 897,
        "parcelas": 12,
        "destaque": True,
        "icone": "py",
        "resumo": "Lógica, Python moderno, automação e seu primeiro projeto publicado.",
        "descricao": (
            "Para quem nunca programou ou quer uma base sólida. Você sai do zero "
            "escrevendo scripts de automação, consumindo APIs e organizando código "
            "com boas práticas."
        ),
        "aprendizados": [
            "Lógica de programação e estruturas de dados",
            "Funções, módulos e orientação a objetos",
            "Automação de planilhas, arquivos e e-mails",
            "Consumo de APIs e web scraping",
            "Git, GitHub e versionamento",
        ],
        "modulos": [
            ("Fundamentos", "Variáveis, tipos, condicionais e laços."),
            ("Estruturas de dados", "Listas, dicionários, conjuntos e tuplas."),
            ("Orientação a objetos", "Classes, herança e composição."),
            ("Automação", "openpyxl, pathlib, smtplib e agendamentos."),
            ("Projeto final", "Uma ferramenta de automação publicada no GitHub."),
        ],
        "proxima_turma": "02/02/2027",
    },
    {
        "slug": "django-web",
        "titulo": "Desenvolvimento Web com Django",
        "categoria": "programacao",
        "nivel": "Intermediário",
        "carga_horaria": 80,
        "modalidade": "Online ao vivo",
        "preco": 1297,
        "parcelas": 12,
        "destaque": True,
        "icone": "dj",
        "resumo": "Crie e publique aplicações web completas com Python e Django.",
        "descricao": (
            "Do primeiro view ao deploy em produção. Construa um sistema completo "
            "com autenticação, banco de dados, API REST e testes automatizados."
        ),
        "aprendizados": [
            "Arquitetura MTV do Django",
            "ORM, migrações e PostgreSQL",
            "Autenticação e permissões",
            "APIs com Django REST Framework",
            "Deploy com Docker",
        ],
        "modulos": [
            ("Primeiros passos", "Projeto, apps, URLs, views e templates."),
            ("Banco de dados", "Models, ORM, admin e migrações."),
            ("Formulários e usuários", "Forms, login, cadastro e permissões."),
            ("API REST", "Serializers, viewsets e autenticação por token."),
            ("Produção", "Testes, Docker, Gunicorn e deploy."),
        ],
        "proxima_turma": "09/02/2027",
    },
    {
        "slug": "javascript-react",
        "titulo": "JavaScript Moderno e React",
        "categoria": "programacao",
        "nivel": "Intermediário",
        "carga_horaria": 72,
        "modalidade": "Online gravado",
        "preco": 997,
        "parcelas": 12,
        "destaque": False,
        "icone": "js",
        "resumo": "Interfaces rápidas e componentizadas com JS, TypeScript e React.",
        "descricao": (
            "Domine o JavaScript atual e construa interfaces modernas com React, "
            "hooks e TypeScript, integrando com APIs reais."
        ),
        "aprendizados": [
            "ES2024+: módulos, async/await e fetch",
            "TypeScript na prática",
            "Componentes, props, estado e hooks",
            "Roteamento e consumo de APIs",
            "Build e deploy de SPAs",
        ],
        "modulos": [
            ("JavaScript essencial", "Sintaxe moderna e DOM."),
            ("Assíncrono", "Promises, async/await e APIs."),
            ("TypeScript", "Tipos, interfaces e generics."),
            ("React", "Componentes, hooks e contexto."),
            ("Projeto final", "Um dashboard React publicado."),
        ],
        "proxima_turma": "Acesso imediato",
    },
    {
        "slug": "analise-de-dados",
        "titulo": "Análise de Dados com Python e SQL",
        "categoria": "dados",
        "nivel": "Iniciante",
        "carga_horaria": 64,
        "modalidade": "Online ao vivo",
        "preco": 1097,
        "parcelas": 12,
        "destaque": True,
        "icone": "db",
        "resumo": "SQL, Pandas e visualização para tomar decisões com dados.",
        "descricao": (
            "Aprenda a extrair, limpar, analisar e apresentar dados. Ideal para "
            "quem quer entrar na área de dados ou usar dados no trabalho atual."
        ),
        "aprendizados": [
            "SQL do SELECT às window functions",
            "Pandas para limpeza e transformação",
            "Estatística descritiva aplicada",
            "Gráficos e dashboards",
            "Storytelling com dados",
        ],
        "modulos": [
            ("SQL", "Consultas, joins, agregações e subqueries."),
            ("Pandas", "DataFrames, limpeza e merges."),
            ("Estatística", "Médias, dispersão e correlação."),
            ("Visualização", "Matplotlib, Plotly e dashboards."),
            ("Case real", "Análise completa de uma base pública."),
        ],
        "proxima_turma": "16/02/2027",
    },
    {
        "slug": "machine-learning",
        "titulo": "Machine Learning e IA Generativa",
        "categoria": "dados",
        "nivel": "Avançado",
        "carga_horaria": 90,
        "modalidade": "Online ao vivo",
        "preco": 1797,
        "parcelas": 12,
        "destaque": False,
        "icone": "ai",
        "resumo": "Modelos preditivos, LLMs e aplicações de IA em produção.",
        "descricao": (
            "Dos modelos clássicos de machine learning à construção de aplicações "
            "com LLMs, RAG e agentes, com foco em projetos aplicáveis no mercado."
        ),
        "aprendizados": [
            "Regressão, classificação e clusterização",
            "Avaliação e validação de modelos",
            "Redes neurais com PyTorch",
            "LLMs, embeddings e RAG",
            "Deploy de modelos como API",
        ],
        "modulos": [
            ("ML clássico", "scikit-learn de ponta a ponta."),
            ("Deep learning", "Redes neurais com PyTorch."),
            ("IA generativa", "Prompting, embeddings e RAG."),
            ("Agentes", "Ferramentas e orquestração."),
            ("MLOps", "Versionamento, monitoramento e deploy."),
        ],
        "proxima_turma": "02/03/2027",
    },
    {
        "slug": "linux-devops",
        "titulo": "Linux e DevOps",
        "categoria": "infra",
        "nivel": "Intermediário",
        "carga_horaria": 70,
        "modalidade": "Híbrido",
        "preco": 1197,
        "parcelas": 12,
        "destaque": False,
        "icone": "ops",
        "resumo": "Linux, Docker, CI/CD e automação de infraestrutura.",
        "descricao": (
            "Administre servidores Linux e automatize todo o ciclo de entrega de "
            "software com containers, pipelines e infraestrutura como código."
        ),
        "aprendizados": [
            "Terminal, permissões e shell script",
            "Docker e Docker Compose",
            "Pipelines CI/CD com GitHub Actions",
            "Terraform e Ansible",
            "Monitoramento e logs",
        ],
        "modulos": [
            ("Linux", "Terminal, usuários, serviços e redes."),
            ("Containers", "Docker, imagens e compose."),
            ("CI/CD", "Testes e deploy automatizados."),
            ("IaC", "Terraform e Ansible."),
            ("Observabilidade", "Prometheus e Grafana."),
        ],
        "proxima_turma": "23/02/2027",
    },
    {
        "slug": "cloud-aws",
        "titulo": "Cloud AWS — Preparatório Cloud Practitioner",
        "categoria": "infra",
        "nivel": "Iniciante",
        "carga_horaria": 40,
        "modalidade": "Online gravado",
        "preco": 697,
        "parcelas": 10,
        "destaque": False,
        "icone": "aws",
        "resumo": "Fundamentos de nuvem e preparação para a certificação AWS.",
        "descricao": (
            "Entenda os principais serviços da AWS e prepare-se para a "
            "certificação Cloud Practitioner com simulados comentados."
        ),
        "aprendizados": [
            "Conceitos de computação em nuvem",
            "EC2, S3, RDS, IAM e VPC",
            "Modelo de responsabilidade compartilhada",
            "Custos e faturamento",
            "Simulados no formato da prova",
        ],
        "modulos": [
            ("Conceitos", "IaaS, PaaS, SaaS e regiões."),
            ("Serviços core", "Computação, armazenamento e banco."),
            ("Segurança", "IAM e boas práticas."),
            ("Custos", "Precificação e ferramentas."),
            ("Simulados", "Questões comentadas."),
        ],
        "proxima_turma": "Acesso imediato",
    },
    {
        "slug": "ciberseguranca",
        "titulo": "Fundamentos de Cibersegurança",
        "categoria": "seguranca",
        "nivel": "Iniciante",
        "carga_horaria": 50,
        "modalidade": "Online ao vivo",
        "preco": 997,
        "parcelas": 12,
        "destaque": False,
        "icone": "sec",
        "resumo": "Proteja sistemas e redes com práticas defensivas e LGPD.",
        "descricao": (
            "Uma introdução prática à segurança da informação, com foco em "
            "defesa, gestão de vulnerabilidades e conformidade com a LGPD."
        ),
        "aprendizados": [
            "Princípios de segurança da informação",
            "Redes, firewalls e VPN",
            "Gestão de vulnerabilidades",
            "Resposta a incidentes",
            "LGPD e boas práticas",
        ],
        "modulos": [
            ("Fundamentos", "Tríade CIA e ameaças comuns."),
            ("Redes", "Protocolos, firewalls e segmentação."),
            ("Hardening", "Proteção de sistemas e contas."),
            ("Incidentes", "Detecção e resposta."),
            ("Governança", "LGPD e políticas."),
        ],
        "proxima_turma": "09/03/2027",
    },
    {
        "slug": "ux-ui",
        "titulo": "UX/UI Design com Figma",
        "categoria": "design",
        "nivel": "Iniciante",
        "carga_horaria": 48,
        "modalidade": "Online ao vivo",
        "preco": 897,
        "parcelas": 12,
        "destaque": False,
        "icone": "ux",
        "resumo": "Pesquisa, prototipação e interfaces centradas no usuário.",
        "descricao": (
            "Aprenda o processo de design de produtos digitais, da pesquisa com "
            "usuários ao protótipo navegável, montando seu portfólio."
        ),
        "aprendizados": [
            "Pesquisa e entrevistas com usuários",
            "Arquitetura de informação",
            "Wireframes e protótipos no Figma",
            "Design systems",
            "Testes de usabilidade",
        ],
        "modulos": [
            ("Descoberta", "Pesquisa e personas."),
            ("Estrutura", "Fluxos e arquitetura de informação."),
            ("Interface", "Grid, tipografia e cor."),
            ("Protótipo", "Figma e interações."),
            ("Portfólio", "Estudo de caso completo."),
        ],
        "proxima_turma": "16/03/2027",
    },
]

DEPOIMENTOS = [
    {
        "nome": "Mariana S.",
        "cargo": "Desenvolvedora Back-end",
        "texto": "Saí do curso de Django com um projeto no portfólio que me rendeu a primeira vaga na área.",
    },
    {
        "nome": "Rafael T.",
        "cargo": "Analista de Dados",
        "texto": "As aulas ao vivo e os cases reais fizeram toda a diferença para eu migrar de carreira.",
    },
    {
        "nome": "Juliana P.",
        "cargo": "Engenheira DevOps",
        "texto": "Conteúdo direto ao ponto e professores que trabalham com isso no dia a dia.",
    },
]

FAQ = [
    ("Preciso ter experiência prévia?", "Os cursos de nível Iniciante não exigem nenhum conhecimento anterior. Os demais indicam os pré-requisitos na página do curso."),
    ("Recebo certificado?", "Sim. Todos os cursos emitem certificado digital com a carga horária, após a conclusão do projeto final."),
    ("Por quanto tempo tenho acesso?", "O acesso às aulas gravadas e materiais é vitalício, incluindo atualizações futuras do curso."),
    ("Quais as formas de pagamento?", "Cartão de crédito em até 12x, Pix ou boleto à vista com desconto."),
    ("Posso pedir reembolso?", "Sim, em até 7 dias após a compra, conforme o Código de Defesa do Consumidor."),
]


def get_curso(slug):
    return next((c for c in CURSOS if c["slug"] == slug), None)
