from common import Environment, FileSystemLoader
from inference.inference import call_groq 

class Chat:
    def __init__(self, base_url, endpoint, speaker_name, speaker_context):
        self.url = base_url + endpoint
        self.env= Environment(loader=FileSystemLoader("/home/deepanshu/Desktop/semantic_rag/template"))
        self.speaker_name = speaker_name
        self.speaker_context = speaker_context

    def prompt_builder( self, memories, speaker_name, speaker_context):

        systemplate = self.env.get_template('lfmSystemPrompt.jinja')
        systemPrompt = systemplate.render(
            speaker_name = speaker_name,
            speaker_context = speaker_context,
            memories=memories

        )

        return systemPrompt

    def message_builder(self, memories, messages):
        message = [
            {
                "role": "system",
                "content": self.prompt_builder(memories, self.speaker_name, self.speaker_context )
            },
            *messages
        ]
        return message

    def send(self, memories, messages):

        return call_groq(
            message= self.message_builder(memories, messages),
            temperature=0.7
        )
