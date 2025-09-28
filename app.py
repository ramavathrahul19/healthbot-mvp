from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from dialogflow_api import get_dialogflow_response

app = Flask(__name__)

@app.route('/sms', methods=['POST'])
def sms_reply():
    user_msg = request.form.get('Body')
    answer = get_dialogflow_response(user_msg)
    resp = MessagingResponse()
    resp.message(answer)
    return str(resp)

if __name__ == '__main__':
    app.run(port=5000, debug=True)
