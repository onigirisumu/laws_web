from datetime import date

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from documents.models import Category, Document


class Command(BaseCommand):
    help = "Loads demo legal documents and creates a local admin user."

    def add_arguments(self, parser):
        parser.add_argument(
            "--skip-admin",
            action="store_true",
            help="Do not create the default admin user.",
        )

    def handle(self, *args, **options):
        categories = [
            "Конституция",
            "Кодекс",
            "Закон",
            "Постановление",
            "Приказ",
            "Инструкция",
            "Положение",
            "Правила",
        ]
        category_map = {}
        for name in categories:
            category, _created = Category.objects.get_or_create(name=name)
            category_map[name] = category

        demo_documents = [
            {
                "title": "Конституция Республики Казахстан",
                "category": "Конституция",
                "document_number": "",
                "adoption_date": date(1995, 8, 30),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Основной закон Республики Казахстан, закрепляющий основы государственного устройства, права и свободы человека.",
                "source_url": "https://adilet.zan.kz/rus/docs/K950001000_",
            },
            {
                "title": "Уголовный кодекс Республики Казахстан",
                "category": "Кодекс",
                "document_number": "№ 226-V ЗРК",
                "adoption_date": date(2014, 7, 3),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет основания уголовной ответственности, виды уголовных правонарушений и наказаний.",
                "source_url": "https://adilet.zan.kz/rus/docs/K1400000226",
            },
            {
                "title": "Гражданский кодекс Республики Казахстан",
                "category": "Кодекс",
                "document_number": "",
                "adoption_date": date(1994, 12, 27),
                "authority": "Верховный Совет Республики Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует имущественные и связанные с ними личные неимущественные отношения участников гражданского оборота.",
                "source_url": "https://adilet.zan.kz/rus/docs/K940001000_",
            },
            {
                "title": "Трудовой кодекс Республики Казахстан",
                "category": "Кодекс",
                "document_number": "№ 414-V ЗРК",
                "adoption_date": date(2015, 11, 23),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Устанавливает правовые основы трудовых отношений, занятости, безопасности и охраны труда.",
                "source_url": "https://adilet.zan.kz/rus/docs/K1500000414",
            },
            {
                "title": "Кодекс Республики Казахстан об административных правонарушениях",
                "category": "Кодекс",
                "document_number": "№ 235-V ЗРК",
                "adoption_date": date(2014, 7, 5),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Содержит составы административных правонарушений, меры взыскания и порядок производства по делам.",
                "source_url": "https://adilet.zan.kz/rus/docs/K1400000235",
            },
            {
                "title": "Предпринимательский кодекс Республики Казахстан",
                "category": "Кодекс",
                "document_number": "№ 375-V ЗРК",
                "adoption_date": date(2015, 10, 29),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет правовые, экономические и социальные условия предпринимательской деятельности.",
                "source_url": "https://adilet.zan.kz/rus/docs/K1500000375",
            },
            {
                "title": "Экологический кодекс Республики Казахстан",
                "category": "Кодекс",
                "document_number": "№ 400-VI ЗРК",
                "adoption_date": date(2021, 1, 2),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует отношения в области охраны окружающей среды и использования природных ресурсов.",
                "source_url": "https://adilet.zan.kz/rus/docs/K2100000400",
            },
            {
                "title": "Кодекс Республики Казахстан «О браке (супружестве) и семье»",
                "category": "Кодекс",
                "document_number": "№ 518-IV",
                "adoption_date": date(2011, 12, 26),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует брачно-семейные отношения, права и обязанности членов семьи.",
                "source_url": "https://adilet.zan.kz/rus/docs/K1100000518",
            },
            {
                "title": "Закон Республики Казахстан «О правовых актах»",
                "category": "Закон",
                "document_number": "№ 480-V ЗРК",
                "adoption_date": date(2016, 4, 6),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет порядок разработки, принятия, регистрации, опубликования и применения правовых актов.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1600000480",
            },
            {
                "title": "Закон Республики Казахстан «О государственной службе Республики Казахстан»",
                "category": "Закон",
                "document_number": "№ 416-V ЗРК",
                "adoption_date": date(2015, 11, 23),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует общественные отношения, связанные с поступлением, прохождением и прекращением государственной службы.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1500000416",
            },
            {
                "title": "Закон Республики Казахстан «О противодействии коррупции»",
                "category": "Закон",
                "document_number": "№ 410-V ЗРК",
                "adoption_date": date(2015, 11, 18),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Устанавливает меры предупреждения коррупции, выявления коррупционных правонарушений и устранения их последствий.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1500000410",
            },
            {
                "title": "Закон Республики Казахстан «Об образовании»",
                "category": "Закон",
                "document_number": "№ 319-III",
                "adoption_date": date(2007, 7, 27),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует общественные отношения в области образования и определяет принципы государственной политики.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z070000319_",
            },
            {
                "title": "Закон Республики Казахстан «О персональных данных и их защите»",
                "category": "Закон",
                "document_number": "№ 94-V",
                "adoption_date": date(2013, 5, 21),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет порядок сбора, обработки и защиты персональных данных.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1300000094",
            },
            {
                "title": "Закон Республики Казахстан «О доступе к информации»",
                "category": "Закон",
                "document_number": "№ 401-V ЗРК",
                "adoption_date": date(2015, 11, 16),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует отношения по реализации права на получение и распространение информации.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1500000401",
            },
            {
                "title": "Закон Республики Казахстан «О государственных закупках»",
                "category": "Закон",
                "document_number": "№ 434-V ЗРК",
                "adoption_date": date(2015, 12, 4),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет порядок осуществления государственных закупок товаров, работ и услуг.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1500000434",
            },
            {
                "title": "Закон Республики Казахстан «О государственных услугах»",
                "category": "Закон",
                "document_number": "№ 88-V",
                "adoption_date": date(2013, 4, 15),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует отношения в сфере оказания государственных услуг физическим и юридическим лицам.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1300000088",
            },
            {
                "title": "Закон Республики Казахстан «О языках в Республике Казахстан»",
                "category": "Закон",
                "document_number": "№ 151-I",
                "adoption_date": date(1997, 7, 11),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет правовые основы функционирования языков в Республике Казахстан.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z970000151_",
            },
            {
                "title": "Закон Республики Казахстан «О местном государственном управлении и самоуправлении»",
                "category": "Закон",
                "document_number": "№ 148-II",
                "adoption_date": date(2001, 1, 23),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет компетенцию местных представительных и исполнительных органов.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z010000148_",
            },
            {
                "title": "Закон Республики Казахстан «Об электронном документе и электронной цифровой подписи»",
                "category": "Закон",
                "document_number": "№ 370-II",
                "adoption_date": date(2003, 1, 7),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Устанавливает правовые основы использования электронных документов и электронной цифровой подписи.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z030000370_",
            },
            {
                "title": "Закон Республики Казахстан «Об информатизации»",
                "category": "Закон",
                "document_number": "№ 418-V ЗРК",
                "adoption_date": date(2015, 11, 24),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует отношения в сфере информатизации, электронных информационных ресурсов и информационных систем.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z1500000418",
            },
            {
                "title": "Закон Республики Казахстан «Об архивном деле»",
                "category": "Закон",
                "document_number": "№ 326-I",
                "adoption_date": date(1998, 12, 22),
                "authority": "Республика Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет правовые основы формирования, хранения, учета и использования архивных документов.",
                "source_url": "https://adilet.zan.kz/rus/docs/Z980000326_",
            },
            {
                "title": "Постановление Правительства Республики Казахстан «Об утверждении Правил документирования»",
                "category": "Постановление",
                "document_number": "№ 703",
                "adoption_date": date(2018, 10, 31),
                "authority": "Правительство Республики Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет порядок подготовки, оформления и хранения управленческих документов.",
                "source_url": "https://adilet.zan.kz/rus/docs/P1800000703",
            },
            {
                "title": "Постановление Правительства Республики Казахстан «Об утверждении Правил оказания государственных услуг»",
                "category": "Постановление",
                "document_number": "№ 39",
                "adoption_date": date(2020, 1, 31),
                "authority": "Правительство Республики Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Регулирует организационные вопросы оказания государственных услуг.",
                "source_url": "https://adilet.zan.kz/rus/docs/P2000000039",
            },
            {
                "title": "Постановление Правительства Республики Казахстан «Об утверждении Концепции правовой политики»",
                "category": "Постановление",
                "document_number": "№ 674",
                "adoption_date": date(2021, 10, 15),
                "authority": "Правительство Республики Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Содержит основные направления развития правовой системы и законодательства.",
                "source_url": "https://adilet.zan.kz/rus/docs/P2100000674",
            },
            {
                "title": "Приказ Министра юстиции Республики Казахстан «Об утверждении Правил государственной регистрации нормативных правовых актов»",
                "category": "Приказ",
                "document_number": "№ 708",
                "adoption_date": date(2016, 9, 27),
                "authority": "Министерство юстиции Республики Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет процедуру государственной регистрации нормативных правовых актов.",
                "source_url": "https://adilet.zan.kz/rus/docs/V1600014275",
            },
            {
                "title": "Приказ Министра образования и науки Республики Казахстан «Об утверждении Типовых правил деятельности организаций образования»",
                "category": "Приказ",
                "document_number": "№ 595",
                "adoption_date": date(2018, 10, 30),
                "authority": "Министерство образования и науки Республики Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Определяет порядок деятельности организаций образования соответствующих типов.",
                "source_url": "https://adilet.zan.kz/rus/docs/V1800017657",
            },
            {
                "title": "Приказ Министра финансов Республики Казахстан «Об утверждении Правил ведения бухгалтерского учета»",
                "category": "Приказ",
                "document_number": "№ 241",
                "adoption_date": date(2015, 3, 31),
                "authority": "Министерство финансов Республики Казахстан",
                "status": Document.STATUS_ACTIVE,
                "description": "Устанавливает порядок ведения бухгалтерского учета организациями.",
                "source_url": "https://adilet.zan.kz/rus/docs/V1500010926",
            },
            {
                "title": "Инструкция по делопроизводству в государственных органах",
                "category": "Инструкция",
                "document_number": "№ 31",
                "adoption_date": date(2020, 2, 10),
                "authority": "Уполномоченный государственный орган",
                "status": Document.STATUS_ARCHIVE,
                "description": "Демонстрационная запись для раздела инструкций с описанием правил работы с документами.",
                "source_url": "https://adilet.zan.kz/rus",
            },
            {
                "title": "Положение о порядке ведения электронного архива",
                "category": "Положение",
                "document_number": "№ 12",
                "adoption_date": date(2022, 5, 12),
                "authority": "Уполномоченный государственный орган",
                "status": Document.STATUS_DRAFT,
                "description": "Демонстрационное положение о хранении электронных документов и доступе к архивным материалам.",
                "source_url": "https://adilet.zan.kz/rus",
            },
            {
                "title": "Правила использования информационных систем государственных органов",
                "category": "Правила",
                "document_number": "№ 146",
                "adoption_date": date(2021, 8, 18),
                "authority": "Уполномоченный государственный орган",
                "status": Document.STATUS_ACTIVE,
                "description": "Описывает общие требования к эксплуатации информационных систем и защите служебной информации.",
                "source_url": "https://adilet.zan.kz/rus",
            },
            {
                "title": "Правила внутреннего трудового распорядка организации",
                "category": "Правила",
                "document_number": "№ 5",
                "adoption_date": date(2019, 1, 14),
                "authority": "Организация",
                "status": Document.STATUS_INACTIVE,
                "description": "Пример локального документа, утратившего силу после утверждения новой редакции.",
                "source_url": "https://adilet.zan.kz/rus",
            },
        ]

        created_count = 0
        updated_count = 0
        for item in demo_documents:
            category = category_map[item.pop("category")]
            _document, created = Document.objects.update_or_create(
                title=item["title"],
                defaults={**item, "category": category},
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        if not options["skip_admin"]:
            self.create_admin_user()

        self.stdout.write(
            self.style.SUCCESS(
                f"Demo data ready: created {created_count}, updated {updated_count} documents."
            )
        )

    def create_admin_user(self):
        User = get_user_model()
        username = "admin"
        password = "admin12345"
        if User.objects.filter(username=username).exists():
            self.stdout.write("Admin user already exists: admin")
            return

        User.objects.create_superuser(username=username, email="", password=password)
        self.stdout.write(self.style.SUCCESS("Created admin user: admin / admin12345"))
