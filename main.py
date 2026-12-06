from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty

KV = '''
BoxLayout:
    orientation: 'vertical'
    padding: '24dp'
    spacing: '16dp'
    Label:
        text: 'Voice Call Control'
        font_size: '26sp'
        bold: True
        size_hint_y: None
        height: '56dp'
    Label:
        text: app.status
        halign: 'center'
        valign: 'middle'
        text_size: self.size
    Label:
        text: 'Planned commands:\\n“Answer the call”\\n“Call [contact name]”'
        halign: 'center'
        valign: 'middle'
        text_size: self.size
'''

class VoiceCallControlApp(App):
    status = StringProperty(
        "Prototype screen ready. Voice and phone-call integration are not connected yet."
    )

    def build(self):
        return Builder.load_string(KV)

if __name__ == "__main__":
    VoiceCallControlApp().run()
