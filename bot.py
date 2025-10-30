import telebot

bot = telebot.TeleBot("YOUR_TOKEN_HERE")

@bot.message_handler(content_types=['new_chat_members'])
def new_member(message):
    bot.send_message(message.chat.id, "Я принял нового пользователя!")
    bot.approve_chat_join_request(message.chat.id, message.from_user.id)

bot.polling()
