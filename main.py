from douyin.douyin import Douyin


dou_yin = Douyin("douyin.text", "match_video.text", "match_comment.text")


def select_platform():
    while True:
        print("平台:")
        print("1.抖音")
        print("2.快手")
        print("3.知乎")
        platform_num = input("请选择平台:")
        if platform_num == "1":
            dou_yin.login()
            select_douyin_function()
        elif platform_num == "2":
            print("建设中...")
        elif platform_num == "3":
            print("建设中...")
        else:
            print("输入有误")


def select_douyin_function():
    while True:
        print("抖音功能:")
        print("1.账户链接")
        print("2.视频链接")
        print("3.私信自动回复")
        print("4.关键词搜索自动评论(推荐)")
        print("5.粉丝私信关怀(最近粉丝)")
        print("6.返回上一级")
        function_num = input("请选择抖音功能:")
        if function_num == "1" or function_num == "2":
            select_douyin_operation(function_num)
        elif function_num == "3":
            select_douyin_message_monitoring()
        elif function_num == "4":
            if not dou_yin.is_login:
                print("请先登录...")
                dou_yin.login()
                if not dou_yin.is_login:
                    print("登录失败，无法继续操作。")
                    continue
            n = input("每个关键词评论几条视频 (直接回车默认3，建议别超过5): ").strip()
            dou_yin.search_keyword_comments(int(n) if n.isdigit() and int(n) > 0 else 3)
        elif function_num == "5":
            if not dou_yin.is_login:
                print("请先登录...")
                dou_yin.login()
                if not dou_yin.is_login:
                    print("登录失败，无法继续操作。")
                    continue
            n = input("给多少个最近粉丝发私信 (直接回车默认10，首次建议3以内试水): ").strip()
            fan_count = int(n) if n.isdigit() and int(n) > 0 else 10
            print("发送间隔固定为20~120秒随机，内容会在天气/笑话/寒暄/日常里轮换，开场白随时间变化。")
            dou_yin.send_fan_greetings(fan_count=fan_count)
        elif function_num == "6":
            select_platform()
        else:
            print("输入有误")


def select_douyin_operation(function_num):
    while True:
        print("抖音操作:")
        print("1.简单评论模式")
        print("2.评论区评论模式")
        print("3.返回上一级")
        operation_num = input("请选择抖音操作:")
        if operation_num == "1" or operation_num == "2":

            if not dou_yin.is_login:
                print("请先登录...")
                dou_yin.login()
                if not dou_yin.is_login:
                    print("登录失败，无法继续操作。")
                    continue  # 回到操作选择

            if function_num == "1":
                dou_yin.search_account(operation_num)
            elif function_num == "2":
                dou_yin.search_video(operation_num)
        elif operation_num == "3":
            select_douyin_function()
        else:
            print("输入有误")


def select_douyin_message_monitoring():
    while True:
        if not dou_yin.is_login:
            print("请先登录...")
            dou_yin.login()
            if not dou_yin.is_login:
                print("登录失败，无法进行私信回复设置。")
                return

        print("\n私信自动回复功能:")
        print("1.开始监控私信")
        print("2.停止监控私信")
        print("3.设置自定义回复消息")
        print("4.切换回复模式")
        print("5.切换调试模式")
        print("6.更新Coze凭证")
        print("7.设置AI回复风格")
        print("8.测试Coze API")
        print("9.返回上一级")
        monitoring_num = input("请选择操作:")

        if monitoring_num == "1":
            dou_yin.start_message_monitoring()
        elif monitoring_num == "2":
            dou_yin.stop_message_monitoring()
        elif monitoring_num == "3":
            custom_message = input("请输入自定义回复消息: ")
            dou_yin.set_custom_message(custom_message)
        elif monitoring_num == "4":
            print("回复模式:")
            print("1.AI智能回复")
            print("2.自定义消息回复")
            mode_num = input("请选择回复模式: ")
            if mode_num == "1":
                dou_yin.toggle_ai_reply(True)
            elif mode_num == "2":
                dou_yin.toggle_ai_reply(False)
            else:
                print("输入有误")
        elif monitoring_num == "5":
            print("调试模式:")
            print("1.开启调试")
            print("2.关闭调试")
            debug_num = input("请选择: ")
            if debug_num == "1":
                dou_yin.toggle_debug_mode(True)
            elif debug_num == "2":
                dou_yin.toggle_debug_mode(False)
            else:
                print("输入有误")
        elif monitoring_num == "6":
            print("更新Coze凭证:")
            print("(DeepSeek直连版：令牌填 sk- 开头的 DeepSeek API Key，机器人ID填模型名 deepseek-v4-flash)")
            token = input("请输入令牌 (直接回车跳过): ")
            bot_id = input("请输入机器人ID/模型名 (直接回车跳过): ")
            dou_yin.update_coze_credentials(token if token else None, bot_id if bot_id else None)
        elif monitoring_num == "7":
            print("AI回复风格:")
            print("1.高冷女主播")
            print("2.热情活泼")
            print("3.商务专业")
            print("4.自定义风格")
            style_num = input("请选择风格: ")
            if style_num == "1":
                dou_yin.set_system_prompt("你是高冷女主播，回复风格干脆简短，语气高冷但不失礼貌")
            elif style_num == "2":
                dou_yin.set_system_prompt("你是热情活泼的女主播，回复要充满感情，使用适当的表情符号，语气活泼亲切")
            elif style_num == "3":
                dou_yin.set_system_prompt("你是商务专业人士，回复要简洁专业，态度礼貌得体，语气沉稳可靠")
            elif style_num == "4":
                custom_prompt = input("请输入自定义风格提示词: ")
                dou_yin.set_system_prompt(custom_prompt)
            else:
                print("输入有误")
        elif monitoring_num == "8":
            try:
                # CozeClient 实例已在 Douyin 类中
                print("测试AI接口连接...")
                print(f"使用密钥: {dou_yin.coze_token[:5]}... 模型: {dou_yin.coze_bot_id}")
                test_message = "你好，请做个简单自我介绍"
                print(f"发送测试消息: {test_message} (使用当前系统提示词: {dou_yin.system_prompt[:30]}...)")
                if hasattr(dou_yin, 'coze_client') and dou_yin.coze_client is not None:
                    dou_yin.coze_client.debug_mode = dou_yin.debug_mode
                    response = dou_yin.coze_client.get_response(test_message, dou_yin.system_prompt)
                    print(f"收到回复: {response}")
                else:
                    print("错误: Douyin 实例中未找到 coze_client 或未初始化。")
                print("AI接口测试完成")
            except Exception as e:
                print(f"测试过程中出错: {e}")
                import traceback
                traceback.print_exc()
        elif monitoring_num == "9":
            select_douyin_function()
            break
        else:
            print("输入有误")


select_platform()
