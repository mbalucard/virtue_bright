import os
from dotenv import load_dotenv


load_dotenv()


class DockerPostgreSQL:
    """docker-postgresql"""
    type = 'PostgreSQL'
    user = os.getenv('DockerPostgreSQLUser')
    password = os.getenv('DockerPostgreSQLPassword')
    host = os.getenv('DockerPostgreSQLHost')
    database = os.getenv('DockerPostgreSQLDatabase')


class ConfigRedis:
    """配置Redis"""
    HOST = os.getenv("REDIS_HOST", "localhost")
    PORT = os.getenv("REDIS_PORT", 6379)
    PASSWORD = os.getenv("REDIS_PASSWORD", None)
    DB = os.getenv("REDIS_DB", 0)
    TIMEOUT = os.getenv("SESSION_TIMEOUT", 300)  # 会话过期时间
    TTL = os.getenv("REDIS_TTL", 3600)  # 会话超时时间


if __name__ == '__main__':
    print(DockerPostgreSQL.host)
    print(RedisServer.Host)
    print(DockerPostgreSQL.database)