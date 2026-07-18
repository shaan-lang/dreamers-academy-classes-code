class settings:
  _instance = None
  def __new__(cls):
    if cls._instance is None:
      cls._instance = super().__new__(cls)
      cls._instance.volume=100
      cls._instance.language=''

    return cls._instance



s1=settings()


print(s1.volume)