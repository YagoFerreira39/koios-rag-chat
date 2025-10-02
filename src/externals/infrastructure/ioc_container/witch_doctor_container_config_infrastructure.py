from witch_doctor import WitchDoctor, InjectionType

from src.adapters.controllers.ask_rag_controller import AskRAGController
from src.adapters.controllers.session_controller import SessionController
from src.adapters.extensions.chat_message_extension import ChatMessageExtension
from src.adapters.extensions.chat_session_extension import ChatSessionExtension
from src.adapters.ports.controllers.i_ask_rag_controller import IAskRAGController
from src.adapters.ports.controllers.i_session_controller import ISessionController
from src.adapters.repositories.mongodb.chat_repository import ChatRepository
from src.adapters.repositories.vector_storage.pinecone_repository import (
    PineconeRepository,
)
from src.application.ports.extensions.i_chat_message_extension import (
    IChatMessageExtension,
)
from src.application.ports.extensions.i_chat_session_extension import (
    IChatSessionExtension,
)
from src.application.ports.repositories.mongodb.i_chat_repository import IChatRepository
from src.application.ports.repositories.vector_storage.i_pinecone_repository import (
    IPineconeRepository,
)
from src.application.ports.service.i_llama_client_service import ILlamaClientService
from src.application.ports.service.i_rag_chat_service import IRAGChatService
from src.application.ports.use_cases.i_ask_rag_use_case import IAskRAGUseCase
from src.application.ports.use_cases.i_create_session_use_case import (
    ICreateSessionUseCase,
)
from src.application.ports.use_cases.i_get_session_use_case import IGetSessionUseCase
from src.application.use_cases.ask_rag_use_case import AskRAGUseCase
from src.application.use_cases.create_session_use_case import CreateSessionUseCase
from src.application.use_cases.get_session_use_case import GetSessionUseCase
from src.externals.infrastructure.mongodb.mongo_db_infrastructure import (
    MongoDbInfrastructure,
)
from src.externals.ports.infrastructure.ioc_container.i_ioc_container_config_infrastructure import (
    IIocContainerConfigInfrastructure,
)
from src.externals.ports.infrastructure.mongodb.i_mongo_db_infrastructure import (
    IMongoDbInfrastructure,
)
from src.externals.service.llama_client_service import LlamaClientService
from src.externals.service.rag_chat_service import RAGChatService


class WitchDoctorContainerConfigInfrastructure(IIocContainerConfigInfrastructure):
    @classmethod
    def __create_use_cases_container(cls):
        use_cases_container = WitchDoctor.container("use_cases")

        use_cases_container(IAskRAGUseCase, AskRAGUseCase, InjectionType.SINGLETON)
        use_cases_container(
            ICreateSessionUseCase, CreateSessionUseCase, InjectionType.SINGLETON
        )
        use_cases_container(
            IGetSessionUseCase, GetSessionUseCase, InjectionType.SINGLETON
        )

        return use_cases_container

    @classmethod
    def __create_infrastructures_container(cls):
        infrastructures_container = WitchDoctor.container("infrastructures")

        infrastructures_container(
            IMongoDbInfrastructure, MongoDbInfrastructure, InjectionType.SINGLETON
        )

        return infrastructures_container

    @classmethod
    def __create_services_container(cls):
        services_container = WitchDoctor.container("services")

        services_container(IRAGChatService, RAGChatService, InjectionType.SINGLETON)
        services_container(
            ILlamaClientService, LlamaClientService, InjectionType.SINGLETON
        )

        return services_container

    @classmethod
    def __create_repositories_container(cls):
        repositories_container = WitchDoctor.container("repositories")

        repositories_container(IChatRepository, ChatRepository, InjectionType.SINGLETON)
        repositories_container(
            IPineconeRepository, PineconeRepository, InjectionType.SINGLETON
        )

        return repositories_container

    @classmethod
    def __create_extensions_container(cls):
        extensions_container = WitchDoctor.container("extensions")

        extensions_container(
            IChatMessageExtension, ChatMessageExtension, InjectionType.SINGLETON
        )
        extensions_container(
            IChatSessionExtension, ChatSessionExtension, InjectionType.SINGLETON
        )

        return extensions_container

    @classmethod
    def __create_controllers_container(cls):
        controllers_container = WitchDoctor.container("controllers")

        controllers_container(
            IAskRAGController, AskRAGController, InjectionType.SINGLETON
        )
        controllers_container(
            ISessionController, SessionController, InjectionType.SINGLETON
        )

        return controllers_container

    @classmethod
    def __create_containers(cls):
        cls.__create_use_cases_container()
        cls.__create_infrastructures_container()
        cls.__create_services_container()
        cls.__create_repositories_container()
        cls.__create_extensions_container()
        cls.__create_controllers_container()

    @classmethod
    def __load_containers(cls):
        WitchDoctor.load_container("use_cases")
        WitchDoctor.load_container("infrastructures")
        WitchDoctor.load_container("services")
        WitchDoctor.load_container("repositories")
        WitchDoctor.load_container("extensions")
        WitchDoctor.load_container("controllers")

    @classmethod
    def build_ioc_container(cls):
        cls.__create_containers()
        cls.__load_containers()
