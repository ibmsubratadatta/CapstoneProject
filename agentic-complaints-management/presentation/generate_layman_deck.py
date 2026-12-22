import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_layman_presentation():
    prs = Presentation()
    # 16:9 Widescreen: 13.333 x 7.5 inches
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette: IBM Carbon Enterprise Navy / Blue / White
    C_NAVY = RGBColor(15, 23, 42)       # #0f172a
    C_BLUE = RGBColor(15, 98, 254)      # #0f62fe (Carbon Blue 60)
    C_BLUE_DARK = RGBColor(0, 67, 206)  # #0043ce
    C_WHITE = RGBColor(255, 255, 255)
    C_SURFACE = RGBColor(244, 247, 251) # #f4f7fb
    C_TEXT_DARK = RGBColor(30, 41, 59)  # #1e293b
    C_MUTED = RGBColor(100, 116, 139)   # #64748b
    C_ACCENT_RED = RGBColor(218, 30, 40)
    C_ACCENT_GREEN = RGBColor(25, 128, 56)
    C_ACCENT_AMBER = RGBColor(217, 119, 6)

    blank_slide_layout = prs.slide_layouts[6]

    def add_header(slide, title_text, category_text="CLEARVIEW RETAIL BANK • SIMPLE & SMART BANKING"):
        # Top banner background
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = C_NAVY
        top_bar.line.color.rgb = C_NAVY

        # Category / breadcrumb
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(11.5), Inches(0.3))
        tf = tx_box.text_frame
        p = tf.paragraphs[0]
        p.text = category_text.upper()
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.color.rgb = C_BLUE

        # Main Title
        tx_box2 = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.5), Inches(0.6))
        tf2 = tx_box2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = title_text
        p2.font.size = Pt(20)
        p2.font.bold = True
        p2.font.color.rgb = C_WHITE

        # Bottom accent stripe
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.08), Inches(13.333), Inches(0.04))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = C_BLUE
        stripe.line.color.rgb = C_BLUE

    def add_card(slide, left, top, width, height, title, content_lines, border_color=C_BLUE, bg_color=C_WHITE, title_color=C_NAVY):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)

        tx_box = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.15), Inches(width - 0.36), Inches(height - 0.3))
        tf = tx_box.text_frame
        tf.word_wrap = True

        p_title = tf.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(13.5)
        p_title.font.bold = True
        p_title.font.color.rgb = title_color
        p_title.space_after = Pt(8)

        for line in content_lines:
            p = tf.add_paragraph()
            p.text = line
            p.font.size = Pt(11)
            p.font.color.rgb = C_TEXT_DARK
            p.space_after = Pt(5)

    def set_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # =========================================================================
    # SLIDE 1: Title Slide (Simple & Friendly)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_slide_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = C_NAVY
    bg1.line.color.rgb = C_NAVY

    accent1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(0.15), Inches(3.8))
    accent1.fill.solid()
    accent1.fill.fore_color.rgb = C_BLUE
    accent1.line.color.rgb = C_BLUE

    tb = s1.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(11.0), Inches(4.0))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "CLEARVIEW RETAIL BANK"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    p2 = tf.add_paragraph()
    p2.text = "Smart & Fair Problem Resolution for Customers"
    p2.font.size = Pt(32)
    p2.font.bold = True
    p2.font.color.rgb = C_WHITE
    p2.space_before = Pt(8)

    p3 = tf.add_paragraph()
    p3.text = "How smart digital assistants help bank staff solve customer issues faster, fairer, and with genuine human care."
    p3.font.size = Pt(16)
    p3.font.color.rgb = RGBColor(203, 213, 225)
    p3.space_before = Pt(12)

    p4 = tf.add_paragraph()
    p4.text = "An Everyday Guide to Our New Customer-First Banking System  |  Simple 10-Slide Overview"
    p4.font.size = Pt(11.5)
    p4.font.color.rgb = C_MUTED
    p4.space_before = Pt(28)

    set_speaker_notes(s1, "Welcome everyone. Today we are introducing a new way of handling customer complaints at Clearview Retail Bank. We are using smart digital assistants to help our team solve customer problems in minutes rather than weeks, making sure every customer is treated fairly and compassionately.")

    # =========================================================================
    # SLIDE 2: The Challenge (Everyday Banking Scale)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_slide_layout)
    add_header(s2, "The Daily Challenge: Helping 3.2 Million Customers", "THE REALITY OF RETAIL BANKING")
    add_card(s2, 0.8, 1.4, 3.6, 5.5, "🏦 Our Bank at a Glance", [
        "• Serving 3.2 Million people across the UK",
        "• 420 local high-street branches",
        "• Managing current accounts, mortgages, loans, and credit cards",
        "• A team of 12,400 staff working hard to support our customers"
    ])
    add_card(s2, 4.8, 1.4, 3.6, 5.5, "📬 Huge Volume of Requests", [
        "• Over 50,000 complaints and queries arrive every single month",
        "• Arriving through mobile apps (46%), phone calls (28%), branches (12%), and emails (10%)",
        "• Every request needs care, attention, and quick resolution"
    ])
    add_card(s2, 8.8, 1.4, 3.7, 5.5, "🎯 What Customers Expect", [
        "• Quick answers — not days of waiting",
        "• Fair refunds when something goes wrong",
        "• Clear, friendly explanations without bank jargon",
        "• Extra support when facing illness or tough times"
    ])
    set_speaker_notes(s2, "Clearview Retail Bank serves over 3.2 million customers. Every month, we receive over 50,000 messages from customers who ran into an issue—like a broken ATM or an unexpected fee. Our goal is to make sure every single customer gets a quick, fair, and friendly answer.")

    # =========================================================================
    # SLIDE 3: Why Old Ways Were Slow
    # =========================================================================
    s3 = prs.slides.add_slide(blank_slide_layout)
    add_header(s3, "Why Did Problem Solving Used to Take So Long?", "THE OLD WAY VS WHAT WENT WRONG")
    add_card(s3, 0.8, 1.4, 3.6, 5.5, "🔀 Lost in the Shuffle (40%)", [
        "• 4 out of 10 customer messages were initially sent to the wrong department",
        "• Messages got bounced back and forth between teams",
        "• Added 2 to 3 days of waiting before anyone even started investigating"
    ], border_color=C_ACCENT_RED, title_color=C_ACCENT_RED)
    add_card(s3, 4.8, 1.4, 3.6, 5.5, "🔍 Too Many Computer Screens", [
        "• Bank staff had to open 5 different computer systems to find a single receipt or ATM log",
        "• Staff spent over 60% of their day just copy-pasting numbers",
        "• Left less time to actually talk with and help the customer"
    ], border_color=C_ACCENT_RED, title_color=C_ACCENT_RED)
    add_card(s3, 8.8, 1.4, 3.7, 5.5, "⏳ 7 to 10 Days of Waiting", [
        "• Simple refunds took over a week to get approved",
        "• Approvals got stuck in slow manager email inboxes",
        "• Customers felt unheard and stressed while waiting"
    ], border_color=C_ACCENT_RED, title_color=C_ACCENT_RED)
    set_speaker_notes(s3, "In the past, resolving an issue took 7 to 10 days. Why? Because customer emails were often forwarded to the wrong desk, staff had to search across five old computer systems to find receipts, and refund approvals sat in managers' email inboxes for days. We knew we had to fix this.")

    # =========================================================================
    # SLIDE 4: Meet the 4 Digital Assistants
    # =========================================================================
    s4 = prs.slides.add_slide(blank_slide_layout)
    add_header(s4, "Meet the 4 Smart Digital Assistants", "OUR NEW DIGITAL TEAM")
    add_card(s4, 0.8, 1.4, 2.7, 5.5, "1. Intake Helper", [
        "🏷️ Reads & Sorts",
        "",
        "• Reads the customer's message instantly",
        "• Figures out the problem (card, ATM, fee, loan)",
        "• Spots if the customer is stressed or unwell",
        "• Assigns urgent priority"
    ])
    add_card(s4, 3.7, 1.4, 2.7, 5.5, "2. Fact-Finder", [
        "🔎 Gathers Evidence",
        "",
        "• Instantly pulls bank statements & receipts",
        "• Checks ATM error logs in 1 second",
        "• Confirms whether double charges happened",
        "• No more copy-pasting"
    ])
    add_card(s4, 6.6, 1.4, 2.7, 5.5, "3. Rule-Checker", [
        "⚖️ Calculates Fair Refund",
        "",
        "• Checks bank rules & customer rights",
        "• Determines if the bank made an error",
        "• Calculates exact refund + goodwill money",
        "• Flags cases needing manager sign-off"
    ])
    add_card(s4, 9.5, 1.4, 2.9, 5.5, "4. Letter-Writer", [
        "✉️ Explains Clearly",
        "",
        "• Writes clear, polite, jargon-free letters",
        "• Explains exactly what happened and why",
        "• Includes helpline numbers and rights",
        "• Prepares a full summary for staff"
    ])
    set_speaker_notes(s4, "To solve this, we built four digital helpers who work together. The Intake Helper reads and prioritizes the message. The Fact-Finder collects bank receipts and ATM records in seconds. The Rule-Checker applies bank policy and calculates fair refunds. And the Letter-Writer writes a clear, caring response in plain English.")

    # =========================================================================
    # SLIDE 5: How It Works Step-by-Step
    # =========================================================================
    s5 = prs.slides.add_slide(blank_slide_layout)
    add_header(s5, "How a Customer Issue Gets Solved in Minutes", "STEP-BY-STEP WORKFLOW")
    add_card(s5, 0.8, 1.4, 5.6, 5.5, "⚡ Fast & Automatic (For Simple Cases)", [
        "Step 1: Customer submits issue on mobile app or website",
        "Step 2: Digital team reads message and pulls bank records in 2 seconds",
        "Step 3: System confirms the bank made an error (e.g. £30 duplicate fee)",
        "Step 4: Safe refund calculated (£30 + £15 apology goodwill)",
        "Step 5: Friendly explanation letter sent automatically within 5 seconds!",
        "",
        "👉 70% of straightforward issues are solved in under 1 minute!"
    ], border_color=C_ACCENT_GREEN, title_color=C_ACCENT_GREEN)
    add_card(s5, 6.8, 1.4, 5.7, 5.5, "🛡️ Extra Human Care (For Complex Cases)", [
        "When an issue is sensitive or involves large amounts:",
        "",
        "• Customer is dealing with illness, bereavement, or debt",
        "• Refund is greater than £150",
        "• Customer is seeking legal advice",
        "",
        "🛑 The system immediately pauses and hands the case to an experienced human manager with all facts pre-gathered."
    ], border_color=C_BLUE, title_color=C_BLUE)
    set_speaker_notes(s5, "Here is how it works in real life: for simple issues like a £30 duplicate charge, the digital team finds the receipt, calculates the refund, and sends a clear apology letter in seconds. But whenever a case is complex, sensitive, or over £150, the system immediately pauses and hands everything to a human manager to review.")

    # =========================================================================
    # SLIDE 6: Special Care for Vulnerable Customers
    # =========================================================================
    s6 = prs.slides.add_slide(blank_slide_layout)
    add_header(s6, "Special Care for Customers in Difficult Circumstances", "COMPASSIONATE BANKING")
    add_card(s6, 0.8, 1.4, 3.6, 5.5, "🏥 Recognizing Tough Times", [
        "The system listens carefully for signs of:",
        "",
        "• Serious health issues or medical treatments",
        "• Bereavement or loss of a loved one",
        "• Job loss or severe financial worry",
        "• Older customers struggling with technology"
    ], border_color=C_ACCENT_AMBER, title_color=C_ACCENT_AMBER)
    add_card(s6, 4.8, 1.4, 3.6, 5.5, "🛑 Instant Safety Lock", [
        "• The system NEVER sends an automated reply to a customer in distress",
        "• Fast-tracks the case to top priority (under 4 hours)",
        "• Connects the customer with our specialized Care Team",
        "• Ensures personal, warm, one-to-one human support"
    ], border_color=C_ACCENT_AMBER, title_color=C_ACCENT_AMBER)
    add_card(s6, 8.8, 1.4, 3.7, 5.5, "🤝 Practical Help Offered", [
        "• Dedicated phone lines with no waiting queues",
        "• Clear information on free debt advice charities (like StepChange)",
        "• Flexible payment plans and fee waivers",
        "• Treating people like human beings, not ticket numbers"
    ], border_color=C_ACCENT_AMBER, title_color=C_ACCENT_AMBER)
    set_speaker_notes(s6, "We believe banking should have a heart. If an elderly customer or someone undergoing medical treatment reaches out, our system immediately flags them for special care. Automated replies are turned off, and the case is given top priority so an experienced specialist can provide warm, one-on-one personal assistance.")

    # =========================================================================
    # SLIDE 7: Humans Always Stay in Charge
    # =========================================================================
    s7 = prs.slides.add_slide(blank_slide_layout)
    add_header(s7, "Humans in Control: Safe, Fair & Accountable", "GOVERNANCE & SAFETY")
    add_card(s7, 0.8, 1.4, 3.6, 5.5, "🔒 Strict Safety Rules", [
        "The computer is NOT allowed to make big decisions alone:",
        "",
        "• Any refund over £150 MUST be approved by a human",
        "• Any vulnerable customer MUST be helped by a human",
        "• If the computer is unsure, it ALWAYS asks a human"
    ])
    add_card(s7, 4.8, 1.4, 3.6, 5.5, "👀 Easy Supervisor Screen", [
        "Bank managers get a clean, simple dashboard:",
        "",
        "• Shows customer message on one side, bank records on the other",
        "• Managers can approve, change the refund, or write personal notes",
        "• Managers have the final say on every sensitive decision"
    ])
    add_card(s7, 8.8, 1.4, 3.7, 5.5, "📝 Complete Digital Diary", [
        "• Every single action is permanently recorded in a tamper-proof digital log",
        "• Who checked the file, who approved the refund, and what was said",
        "• 100% transparent and ready for official banking regulators"
    ])
    set_speaker_notes(s7, "Technology helps do the heavy lifting, but humans always stay in control. Computers cannot approve refunds over £150 or make decisions for vulnerable customers. Bank managers have a clear dashboard where they review the facts and make the final call, and every step is recorded in a transparent digital audit log.")

    # =========================================================================
    # SLIDE 8: 3 Real-Life Examples
    # =========================================================================
    s8 = prs.slides.add_slide(blank_slide_layout)
    add_header(s8, "Real-Life Examples from Daily Banking", "HOW IT WORKS IN PRACTICE")
    add_card(s8, 0.8, 1.4, 3.6, 5.5, "🛒 1. Grocery Double Charge", [
        "Customer: Eleanor",
        "Issue: Charged £120 twice at the grocery store.",
        "",
        "What the System Did:",
        "• Checked bank ledger in 1 second",
        "• Confirmed the grocery store made a mistake",
        "• Refunded £120 + £25 goodwill apology",
        "• Resolved in under 1 minute!"
    ], border_color=C_ACCENT_GREEN, title_color=C_ACCENT_GREEN)
    add_card(s8, 4.8, 1.4, 3.6, 5.5, "🏧 2. ATM Didn't Give Cash", [
        "Customer: Marcus",
        "Issue: ATM kept card and didn't dispense £250.",
        "",
        "What the System Did:",
        "• Checked machine error log: confirmed cash jam",
        "• Calculated £250 cash refund + £15 travel cost (£265)",
        "• Exceeded £150 limit: Manager reviewed & approved in 1 hour"
    ], border_color=C_BLUE, title_color=C_BLUE)
    add_card(s8, 8.8, 1.4, 3.7, 5.5, "👵 3. Pensioner Needing Care", [
        "Customer: Margaret (Age 74)",
        "Issue: Pension held while undergoing medical treatment.",
        "",
        "What the System Did:",
        "• Spotted health & financial distress keywords",
        "• Stopped automated reply immediately",
        "• Senior specialist called Margaret to fix issue & release funds"
    ], border_color=C_ACCENT_AMBER, title_color=C_ACCENT_AMBER)
    set_speaker_notes(s8, "Let's look at three quick real-world examples. First, Eleanor's double grocery charge was refunded in under a minute. Second, Marcus's £250 ATM jam was verified from machine logs and approved by a manager in an hour. Third, Margaret, an elderly cancer patient, received immediate personal phone support from a caring specialist who released her pension.")

    # =========================================================================
    # SLIDE 9: Real Benefits You Can Measure
    # =========================================================================
    s9 = prs.slides.add_slide(blank_slide_layout)
    add_header(s9, "Big Wins for Customers and the Bank", "MEASURABLE RESULTS")
    add_card(s9, 0.8, 1.4, 3.6, 5.5, "⏱️ 10x Faster Resolutions", [
        "• Waiting time dropped from 8 days to under 24 hours",
        "• 70% of simple cases solved in less than 1 minute",
        "• Zero customer messages lost in the wrong department"
    ], border_color=C_BLUE, title_color=C_BLUE)
    add_card(s9, 4.8, 1.4, 3.6, 5.5, "❤️ Better Customer Care", [
        "• 100% of vulnerable customers given personal specialist help",
        "• Friendly, clear letters instead of cold computer messages",
        "• Customers get their money back when they need it most"
    ], border_color=C_ACCENT_GREEN, title_color=C_ACCENT_GREEN)
    add_card(s9, 8.8, 1.4, 3.7, 5.5, "💰 £21.6M Annual Savings", [
        "• Processing cost per issue dropped from £48 down to £11",
        "• Staff spend time having meaningful conversations, not copy-pasting",
        "• Avoids costly regulatory fines through fair treatment"
    ], border_color=C_BLUE, title_color=C_BLUE)
    set_speaker_notes(s9, "The results are dramatic: problem resolution time has dropped from eight days to under twenty-four hours, with simple issues solved in seconds. 100% of vulnerable customers receive dedicated personal care, handling costs drop by 75%, and the bank saves over twenty-one million pounds a year while making customers happier.")

    # =========================================================================
    # SLIDE 10: Conclusion & Looking Ahead
    # =========================================================================
    s10 = prs.slides.add_slide(blank_slide_layout)
    add_header(s10, "Summary: Fast Technology with a Human Heart", "CONCLUSION & NEXT STEPS")
    add_card(s10, 0.8, 1.4, 5.6, 5.5, "🌟 What We Have Built", [
        "• A smart, modern system that fixes customer problems fast",
        "• Clear explanations in plain English",
        "• Always fair, transparent, and legally sound",
        "• Complete protection for people facing tough times",
        "• Human managers always in the driver's seat"
    ], border_color=C_BLUE, title_color=C_BLUE)
    add_card(s10, 6.8, 1.4, 5.7, 5.5, "🚀 What Is Coming Next", [
        "• Voice Call Support: Helping call centre agents listen & take notes during live phone calls",
        "• Early Warning System: Spotting faulty ATMs or merchant card bugs before customers even notice",
        "• Continuous Feedback: Listening to customer ratings to make our letters even clearer and kinder"
    ], border_color=C_ACCENT_GREEN, title_color=C_ACCENT_GREEN)
    set_speaker_notes(s10, "In conclusion, we have built a modern complaints system that combines the speed of digital assistants with the empathy and wisdom of human bankers. It makes problem solving fast, fair, and compassionate. In the coming year, we will expand this to support live phone calls and detect banking glitches before customers even notice. Thank you very much!")

    # Save presentation
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, "Agentic_Complaints_Management_Layman_10Slides.pptx")
    prs.save(output_path)
    print(f"Layman 10-slide Presentation saved to: {output_path}")

if __name__ == "__main__":
    create_layman_presentation()
