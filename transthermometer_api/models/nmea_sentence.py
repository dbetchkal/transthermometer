from pydantic import BaseModel

class NMEASentence(BaseModel):
	id: str
	created_at: str
	sentence: str

	def values(self):
		return (self.id, self.created_at, self.sentence)

class NewNMEASentence(BaseModel):
	sentence: str

	def values(self):
		return (self.sentence, )