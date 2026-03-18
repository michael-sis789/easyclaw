#!/usr/bin/env python3
"""
EasyClaw WhatsApp Customer Service Bot
Handles Q&A for EasyClaw users and prospects
English first, then multi-language support
"""

import json
import re
from datetime import datetime
from typing import Dict, List, Optional

class EasyClawCSBot:
    """
    Customer Service Bot for EasyClaw
    Answers common questions about the platform
    """
    
    def __init__(self):
        self.knowledge_base = self._load_knowledge_base()
        self.conversation_history = {}
        
    def _load_knowledge_base(self) -> Dict:
        """Load Q&A knowledge base"""
        return {
            # Pricing & Payment
            "pricing": {
                "keywords": ["price", "cost", "rm50", "payment", "how much", "berapa", "多少钱", "价格"],
                "answer": {
                    "en": """EasyClaw is a one-time payment of RM50 for lifetime access.

This includes:
✅ All basic skills (news, market monitor, reminders, etc.)
✅ One-click installation
✅ Lifetime updates
✅ Community support

Premium skills and API service are separate and can be purchased with EC Points (earned from referrals or bought).""",
                    "zh": """EasyClaw 一次性付费 RM50，终身使用。

包含：
✅ 所有基础技能（新闻简报、行情监控、提醒等）
✅ 一键安装
✅ 终身更新
✅ 社区支持

高级技能和API服务需另外购买，可用EC点数支付（推荐赚取或直接购买）。""",
                    "ms": """EasyClaw adalah bayaran sekali RM50 untuk akses seumur hidup.

Termasuk:
✅ Semua kemahiran asas (berita, pemantauan pasaran, peringatan, dll)
✅ Pemasangan satu klik
✅ Kemas kini seumur hidup
✅ Sokongan komuniti

Kemahiran premium dan perkhidmatan API adalah berasingan dan boleh dibeli dengan Mata EC."""
                }
            },
            
            "payment_methods": {
                "keywords": ["payment method", "how to pay", "toyyibpay", "stripe", "bank transfer", "bayar", "怎么付款", "支付方式"],
                "answer": {
                    "en": """We accept:
💳 ToyyibPay - FPX Online Banking (Maybank, CIMB, Public Bank, etc.)
💳 Stripe - Credit/Debit Card (Visa, Mastercard)
💳 Bank Transfer - Manual verification required

After payment, you'll receive an installation token via email instantly.""",
                    "zh": """我们接受：
💳 ToyyibPay - FPX网银（ Maybank、CIMB、Public Bank 等）
💳 Stripe - 信用卡/借记卡（Visa、Mastercard）
💳 银行转账 - 需人工验证

付款后，安装令牌将立即通过邮件发送。""",
                    "ms": """Kami menerima:
💳 ToyyibPay - Perbankan Dalam Talian FPX
💳 Stripe - Kad Kredit/Debit
💳 Pindahan Bank - Pengesahan manual diperlukan

Selepas pembayaran, anda akan menerima token pemasangan melalui email serta-merta."""
                }
            },
            
            # Installation
            "installation": {
                "keywords": ["install", "setup", "how to install", "macos", "windows", "linux", "安装", "设置"],
                "answer": {
                    "en": """Installation is ONE command:
```
curl -sL easyclaw.it.com/i/YOUR_TOKEN | bash
```

Requirements:
• macOS 10.15+ (Windows & Linux coming soon)
• Internet connection
• Terminal access

The installer will:
1. Install Homebrew (if not present)
2. Install Node.js
3. Install OpenClaw
4. Install your selected skills
5. Configure your API keys

Takes about 5 minutes.""",
                    "zh": """安装只需一个命令：
```
curl -sL easyclaw.it.com/i/YOUR_TOKEN | bash
```

要求：
• macOS 10.15+（Windows和Linux即将支持）
• 网络连接
• 终端访问

安装程序将：
1. 安装 Homebrew（如未安装）
2. 安装 Node.js
3. 安装 OpenClaw
4. 安装您选择的技能
5. 配置API密钥

约需5分钟。""",
                    "ms": """Pemasangan adalah SATU arahan:
```
curl -sL easyclaw.it.com/i/YOUR_TOKEN | bash
```

Keperluan:
• macOS 10.15+ (Windows & Linux akan datang)
• Sambungan internet
• Akses Terminal

Pemasang akan:
1. Memasang Homebrew
2. Memasang Node.js
3. Memasang OpenClaw
4. Memasang kemahiran pilihan anda
5. Mengkonfigurasi kunci API

Mengambil masa kira-kira 5 minit."""
                }
            },
            
            "system_requirements": {
                "keywords": ["requirement", "compatible", "macbook", "mac mini", "windows", "linux", "系统要求", "兼容"],
                "answer": {
                    "en": """Currently supported:
✅ macOS 10.15 or higher
✅ MacBook, MacBook Air, MacBook Pro
✅ Mac mini, iMac, Mac Studio

Coming soon:
⏳ Windows 10/11
⏳ Linux (Ubuntu, Debian)

Minimum specs:
• 4GB RAM
• 10GB free storage
• Internet connection""",
                    "zh": """当前支持：
✅ macOS 10.15 或更高版本
✅ MacBook、MacBook Air、MacBook Pro
✅ Mac mini、iMac、Mac Studio

即将推出：
⏳ Windows 10/11
⏳ Linux（Ubuntu、Debian）

最低配置：
• 4GB 内存
• 10GB 可用存储
• 网络连接""",
                    "ms": """Disokong semasa:
✅ macOS 10.15 atau lebih tinggi
✅ MacBook, MacBook Air, MacBook Pro
✅ Mac mini, iMac, Mac Studio

Akan datang:
⏳ Windows 10/11
⏳ Linux (Ubuntu, Debian)

Spesifikasi minimum:
• 4GB RAM
• 10GB storan percuma
• Sambungan internet"""
                }
            },
            
            # API Keys
            "api_keys": {
                "keywords": ["api key", "kimi key", "openai", "how to get", "api密钥", "怎么获取"],
                "answer": {
                    "en": """You have TWO options:

Option 1: Use Your Own Key
• Get from Kimi (platform.moonshot.cn) or OpenAI
• Enter in Dashboard → API Service
• You pay provider directly, we add no markup

Option 2: EasyClaw Managed
• We provide the API service
• +10% on Kimi's price
• Pay with EC Points (earned from referrals)
• No need to manage keys

Get Kimi API Key:
1. Visit platform.moonshot.cn
2. Sign up and verify
3. Create API key
4. Copy to EasyClaw Dashboard""",
                    "zh": """您有两个选择：

选项1：使用自己的密钥
• 从Kimi（platform.moonshot.cn）或OpenAI获取
• 在仪表板 → API服务中输入
• 直接向提供商付款，我们不加价

选项2：EasyClaw托管
• 我们提供API服务
• Kimi价格+10%
• 用EC点数支付（推荐赚取）
• 无需管理密钥

获取Kimi API密钥：
1. 访问 platform.moonshot.cn
2. 注册并验证
3. 创建API密钥
4. 复制到EasyClaw仪表板""",
                    "ms": """Anda mempunyai DUA pilihan:

Pilihan 1: Gunakan Kunci Anda Sendiri
• Dapatkan dari Kimi atau OpenAI
• Masukkan di Dashboard → Perkhidmatan API
• Anda bayar terus kepada pembekal

Pilihan 2: EasyClaw Uruskan
• Kami menyediakan perkhidmatan API
• +10% pada harga Kimi
• Bayar dengan Mata EC
• Tidak perlu urus kunci

Dapatkan Kunci API Kimi:
1. Lawati platform.moonshot.cn
2. Daftar dan sahkan
3. Cipta kunci API
4. Salin ke Dashboard EasyClaw"""
                }
            },
            
            # Skills & Features
            "skills": {
                "keywords": ["skill", "feature", "what can", "do what", "功能", "技能", "能做什么"],
                "answer": {
                    "en": """EasyClaw offers 50+ AI skills across categories:

📰 FREE Basic Skills:
• News Briefing - Daily 9AM news
• Market Monitor - BTC/ETH/Gold alerts
• Reminder Bot - Smart reminders
• File Organizer - Auto-sort files
• Basic CS Bot - Auto-reply

💎 Premium Skills (EC Points):
• Script-to-Voice - AI video creation
• Tax Guard - LHDN tax preparation
• Advanced CS Bot - 24/7 AI support
• Invoice Pro - Auto invoicing
• SEO Optimizer - Content optimization
• And 40+ more...

Visit Dashboard → Skill Marketplace to browse all.""",
                    "zh": """EasyClaw 提供50多种AI技能：

📰 免费基础技能：
• 新闻简报 - 每日9点新闻
• 行情监控 - BTC/ETH/黄金提醒
• 提醒机器人 - 智能提醒
• 文件整理 - 自动分类
• 基础客服机器人

💎 高级技能（EC点数）：
• 脚本转语音 - AI视频制作
• 税务助手 - LHDN报税准备
• 高级客服机器人 - 24/7 AI支持
• 智能发票 - 自动开票
• SEO优化器 - 内容优化
• 还有更多...

访问仪表板 → 技能市场查看全部。""",
                    "ms": """EasyClaw menawarkan 50+ kemahiran AI:

📰 Kemahiran Asas PERCUMA:
• Ringkasan Berita - Berita 9AM harian
• Pemantau Pasaran - Peringatan BTC/ETH/Emas
• Bot Peringatan - Peringatan pintar
• Pengatur Fail - Isih auto
• Bot CS Asas - Balas auto

💎 Kemahiran Premium (Mata EC):
• Skrip-ke-Suara - Penciptaan video AI
• Pengawal Cukai - Persediaan cukai LHDN
• Bot CS Lanjutan - Sokongan AI 24/7
• Invois Pro - Invois auto
• Pengoptimum SEO - Pengoptimuman kandungan
• Dan 40+ lagi...

Lawati Dashboard → Pasaran Kemahiran untuk melayari semua."""
                }
            },
            
            # EC Points & Referral
            "ec_points": {
                "keywords": ["ec point", "referral", "earn", "invite friend", "推荐", "赚取", "积分"],
                "answer": {
                    "en": """EC Points = EasyClaw Credits (1 EC = RM0.01)

How to EARN:
🎁 Refer a friend → 1,000 EC (RM10)
🐛 Report bugs → 500-2,000 EC
💻 Submit skill → 2,000 EC if approved
📅 Stay active → 100 EC/month (30+ days)

How to SPEND:
🛒 Premium skills (200-1,000 EC)
⚡ API service (500-8,000 EC/month)
🎫 Priority support (500 EC)

Get your referral link:
Dashboard → Refer & Earn""",
                    "zh": """EC点数 = EasyClaw积分（1 EC = RM0.01）

如何赚取：
🎁 推荐朋友 → 1,000 EC（RM10）
🐛 报告漏洞 → 500-2,000 EC
💻 提交技能 → 通过后2,000 EC
📅 保持活跃 → 每月100 EC（30天以上）

如何使用：
🛒 高级技能（200-1,000 EC）
⚡ API服务（500-8,000 EC/月）
🎫 优先支持（500 EC）

获取推荐链接：
仪表板 → 推荐赚钱""",
                    "ms": """Mata EC = Kredit EasyClaw (1 EC = RM0.01)

Cara MENAMBAH:
🎁 Rujuk rakan → 1,000 EC (RM10)
🐛 Laporkan pepijat → 500-2,000 EC
💶 Hantar kemahiran → 2,000 EC jika diluluskan
📅 Kekal aktif → 100 EC/bulan

Cara MENGGUNAKAN:
🛒 Kemahiran premium (200-1,000 EC)
⚡ Perkhidmatan API (500-8,000 EC/bulan)
🎫 Sokongan keutamaan (500 EC)

Dapatkan pautan rujukan:
Dashboard → Rujuk & Hasilkan"""
                }
            },
            
            # Troubleshooting
            "not_working": {
                "keywords": ["not working", "error", "failed", "problem", "issue", "bug", "不能用", "错误", "问题"],
                "answer": {
                    "en": """Common fixes:

1. "Command not found"
→ Restart Terminal and try again

2. "Permission denied"
→ Run: chmod +x install.sh

3. "API key invalid"
→ Check Dashboard → API Service
→ Regenerate key if needed

4. Skills not responding
→ Run: openclaw restart

5. WhatsApp not connecting
→ Check QR code scan
→ Ensure phone has internet

Still stuck?
📧 Email: support@easyclaw.it.com
💬 WhatsApp: +60xxxxxxxxx""",
                    "zh": """常见解决方法：

1. "找不到命令"
→ 重启终端后重试

2. "权限被拒绝"
→ 运行：chmod +x install.sh

3. "API密钥无效"
→ 检查仪表板 → API服务
→ 如需请重新生成密钥

4. 技能无响应
→ 运行：openclaw restart

5. WhatsApp无法连接
→ 检查二维码扫描
→ 确保手机有网络

仍有问题？
📧 邮箱：support@easyclaw.it.com
💬 WhatsApp：+60xxxxxxxxx""",
                    "ms": """Pembaikan biasa:

1. "Arahan tidak ditemui"
→ Mula semula Terminal dan cuba lagi

2. "Kebenaran dinafikan"
→ Jalankan: chmod +x install.sh

3. "Kunci API tidak sah"
→ Semak Dashboard → Perkhidmatan API

4. Kemahiran tidak bertindak balas
→ Jalankan: openclaw restart

5. WhatsApp tidak menyambung
→ Semak imbas kod QR
→ Pastikan telefon ada internet

Masih tersekat?
📧 Emel: support@easyclaw.it.com
💬 WhatsApp: +60xxxxxxxxx"""
                }
            },
            
            # Contact & Support
            "contact": {
                "keywords": ["contact", "support", "help", "email", "phone", "联系", "支持", "帮助"],
                "answer": {
                    "en": """Need help? Contact us:

📧 Email: support@easyclaw.it.com
💬 WhatsApp: +60xxxxxxxxx
🌐 Website: easyclaw.it.com

Support hours:
Monday - Friday: 9AM - 6PM (GMT+8)
Saturday: 9AM - 1PM

Priority support available (500 EC Points)
Response within 2 hours""",
                    "zh": """需要帮助？联系我们：

📧 邮箱：support@easyclaw.it.com
💬 WhatsApp：+60xxxxxxxxx
🌐 网站：easyclaw.it.com

支持时间：
周一至周五：9AM - 6PM (GMT+8)
周六：9AM - 1PM

提供优先支持（500 EC点数）
2小时内回复""",
                    "ms": """Perlukan bantuan? Hubungi kami:

📧 Emel: support@easyclaw.it.com
💬 WhatsApp: +60xxxxxxxxx
🌐 Laman web: easyclaw.it.com

Waktu sokongan:
Isnin - Jumaat: 9AM - 6PM (GMT+8)
Sabtu: 9AM - 1PM

Sokongan keutamaan tersedia (500 Mata EC)
Tindak balas dalam 2 jam"""
                }
            },
            
            # Refund
            "refund": {
                "keywords": ["refund", "money back", "cancel", "退款", "取消", "退钱"],
                "answer": {
                    "en": """Refund Policy:

✅ Full refund within 7 days if installer doesn't work
✅ Full refund if we can't resolve technical issues
❌ No refund for change of mind after installation
❌ No refund for EC Points purchases

To request refund:
1. Email support@easyclaw.it.com
2. Include your email and order ID
3. Describe the issue

Refund processed within 3-5 business days.""",
                    "zh": """退款政策：

✅ 安装程序无法使用时7天内全额退款
✅ 我们无法解决技术问题时全额退款
❌ 安装后因改变主意不退款
❌ EC点数购买不退款

申请退款：
1. 发送邮件至 support@easyclaw.it.com
2. 包含您的邮箱和订单号
3. 描述问题

3-5个工作日内处理退款。""",
                    "ms": """Dasar Pemulangan:

✅ Pemulangan penuh dalam 7 hari jika pemasang tidak berfungsi
✅ Pemulangan penuh jika kami tidak dapat selesaikan isu teknikal
❌ Tiada pemulangan untuk perubahan fikiran selepas pemasangan
❌ Tiada pemulangan untuk pembelian Mata EC

Untuk meminta pemulangan:
1. Emel support@easyclaw.it.com
2. Sertakan emel dan ID pesanan anda
3. Huraikan isu

Pemulangan diproses dalam 3-5 hari bekerja."""
                }
            }
        }
    
    def detect_language(self, message: str) -> str:
        """Detect message language"""
        # Simple language detection based on character ranges
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', message))
        
        # Malay keywords
        malay_keywords = ['berapa', 'boleh', 'bagaimana', 'saya', 'anda', 'tidak', 'ya', 'bila']
        malay_count = sum(1 for word in malay_keywords if word in message.lower())
        
        if chinese_chars > 3:
            return 'zh'
        elif malay_count > 0:
            return 'ms'
        else:
            return 'en'
    
    def find_best_match(self, message: str) -> Optional[str]:
        """Find best matching Q&A category"""
        message_lower = message.lower()
        
        best_match = None
        best_score = 0
        
        for category, data in self.knowledge_base.items():
            score = 0
            for keyword in data['keywords']:
                if keyword in message_lower:
                    score += 1
            if score > best_score:
                best_score = score
                best_match = category
        
        return best_match if best_score > 0 else None
    
    def generate_response(self, message: str, user_id: str = None) -> str:
        """Generate response to user message"""
        # Detect language
        lang = self.detect_language(message)
        
        # Find matching category
        category = self.find_best_match(message)
        
        if category:
            answer = self.knowledge_base[category]['answer'].get(lang, 'en')
            return answer
        
        # Default response if no match
        defaults = {
            'en': """I'm not sure I understand. Here are some things I can help with:

• Pricing and payment (RM50 lifetime)
• Installation help
• API key setup
• Skills and features
• EC Points and referrals
• Technical support

Or type "contact" to speak with a human.""",
            
            'zh': """我不太确定您的问题。我可以帮助您：

• 价格和付款（RM50终身）
• 安装帮助
• API密钥设置
• 技能和功能
• EC点数和推荐
• 技术支持

或输入"联系"与人工客服交谈。""",
            
            'ms': """Saya tidak pasti saya faham. Berikut adalah beberapa perkara yang saya boleh bantu:

• Harga dan pembayaran (RM50 seumur hidup)
• Bantuan pemasangan
• Persediaan kunci API
• Kemahiran dan ciri
• Mata EC dan rujukan
• Sokongan teknikal

Ataupun taip "hubungi" untuk bercakap dengan manusia."""
        }
        
        return defaults.get(lang, defaults['en'])
    
    def handle_message(self, message: str, user_id: str = None, platform: str = 'whatsapp') -> str:
        """Main entry point for handling messages"""
        # Store conversation history
        if user_id:
            if user_id not in self.conversation_history:
                self.conversation_history[user_id] = []
            self.conversation_history[user_id].append({
                'timestamp': datetime.now().isoformat(),
                'message': message,
                'platform': platform
            })
        
        # Generate and return response
        response = self.generate_response(message, user_id)
        
        return response


# Quick test function
def test_bot():
    """Test the CS bot"""
    bot = EasyClawCSBot()
    
    test_messages = [
        "How much does it cost?",
        "多少钱？",
        "Berapa harga?",
        "How do I install?",
        "What is EC points?",
        "Not working help",
        "random message"
    ]
    
    for msg in test_messages:
        print(f"\nUser: {msg}")
        print(f"Bot: {bot.handle_message(msg)}")
        print("-" * 50)

if __name__ == '__main__':
    test_bot()
