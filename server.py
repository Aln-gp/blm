from flask import Flask, request, jsonify

app = Flask(__name__)

# قاعدة بيانات مؤقتة لتخزين المستخدمين والرسائل في الذاكرة
users_db = {}
messages_db = []

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "BBM Custom Server is Running", "version": "3.3.13"})

# نقطة تسجيل الدخول أو إنشاء حساب (PIN Registration)
@app.route('/api/v1/user/register', methods=['POST'])
@app.route('/PIN/register', methods=['POST'])
def register():
    data = request.json or request.form
    pin = data.get('pin', 'UNKNOWN_PIN')
    username = data.get('username', 'BBM_User')
    
    users_db[pin] = {"username": username, "status": "Online"}
    print(f"تم تسجيل مستخدم جديد برقم PIN: {pin} واسم: {username}")
    
    return jsonify({
        "status": "success",
        "message": "User registered successfully",
        pin: pin,
        "auth_token": "mock_secure_token_12345"
    })

# نقطة إرسال واستقبال الرسائل (Messaging)
@app.route('/api/v1/message/send', methods=['POST'])
@app.route('/Messenger/send', methods=['POST'])
def send_message():
    data = request.json or request.form
    sender = data.get('sender_pin')
    receiver = data.get('receiver_pin')
    text = data.get('message')
    
    message_packet = {
        "sender": sender,
        "receiver": receiver,
        "text": text
    }
    messages_db.append(message_packet)
    print(f"رسالة جديدة من {sender} إلى {receiver}: {text}")
    
    return jsonify({
        "status": "sent",
        "delivered": True
    })

# نقطة جلب الرسائل (Polling for messages)
@app.route('/api/v1/message/poll', methods=['GET'])
def poll_messages():
    return jsonify({
        "status": "success",
        "messages": messages_db
    })

if __name__ == '__main__':
    # يعمل على المنفذ الافتراضي لاستقبال الاتصالات
    app.run(host='0.0.0.0', port=5000)
