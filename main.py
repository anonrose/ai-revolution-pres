from manim import *
from manim_slides import Slide
import random

# Color theme for AI Evolution presentation
THEME_BG = "#0a1628"
THEME_PRIMARY = "#00d4ff"  # Cyan
THEME_SECONDARY = "#ffd700"  # Gold
THEME_ACCENT = "#00ff88"  # Green
THEME_HIGHLIGHT = "#ff6b6b"  # Coral


# =============================================================================
# HELPER FUNCTIONS FOR ADVANCED ANIMATIONS
# =============================================================================

def create_floating_particles(n=30, x_range=(-7, 7), y_range=(-4, 4), colors=None):
    """Create a group of particles that can float with updaters."""
    if colors is None:
        colors = [THEME_PRIMARY, THEME_ACCENT, THEME_SECONDARY]
    
    particles = VGroup()
    for i in range(n):
        p = Dot(
            point=[
                random.uniform(*x_range),
                random.uniform(*y_range),
                0
            ],
            radius=random.uniform(0.02, 0.06),
            color=random.choice(colors),
            fill_opacity=random.uniform(0.3, 0.7)
        )
        # Store initial position and random phase for animation
        p.init_x = p.get_x()
        p.init_y = p.get_y()
        p.phase = random.uniform(0, TAU)
        p.speed = random.uniform(0.3, 0.8)
        p.amplitude = random.uniform(0.2, 0.5)
        particles.add(p)
    return particles


def add_floating_updater(particles, time_tracker):
    """Add sine-wave floating motion to particles."""
    def updater(mob, dt):
        t = time_tracker.get_value()
        for p in mob:
            new_y = p.init_y + p.amplitude * np.sin(t * p.speed + p.phase)
            new_x = p.init_x + 0.1 * np.sin(t * p.speed * 0.5 + p.phase)
            p.move_to([new_x, new_y, 0])
    particles.add_updater(updater)
    return particles


def create_glow_circle(radius, color, n_layers=5):
    """Create a glowing circle effect with multiple layers."""
    glow = VGroup()
    for i in range(n_layers, 0, -1):
        layer = Circle(
            radius=radius * (1 + i * 0.15),
            color=color,
            fill_opacity=0.1 / i,
            stroke_opacity=0.3 / i,
            stroke_width=2
        )
        glow.add(layer)
    core = Circle(radius=radius, color=color, fill_opacity=0.6, stroke_width=2)
    glow.add(core)
    return glow


def create_pulse_animation(mobject, scale_factor=1.15, duration=0.5):
    """Create a pulse/heartbeat animation."""
    return Succession(
        mobject.animate(rate_func=smooth, run_time=duration/2).scale(scale_factor),
        mobject.animate(rate_func=smooth, run_time=duration/2).scale(1/scale_factor),
    )


def create_progress_arc(radius, percentage, color, stroke_width=8):
    """Create an arc representing a percentage."""
    return Arc(
        radius=radius,
        start_angle=PI/2,
        angle=-TAU * percentage,
        color=color,
        stroke_width=stroke_width
    )


def create_typing_text(text_string, font_size=24, color=WHITE):
    """Create text that can be revealed character by character."""
    return Text(text_string, font_size=font_size, color=color)


class AIEvolutionPresentation(Slide):
    """A presentation covering the evolution of AI from 2022-2026 with stunning animations."""
    
    def construct(self):
        # Time tracker for continuous animations
        self.time = ValueTracker(0)
        
        # ================================================================
        # ACT 1: THE BEGINNING
        # ================================================================
        
        # ============ SLIDE 1: Title ============
        title = Text("The AI Revolution", font_size=72, color=WHITE)
        subtitle = Text("2022 - 2026", font_size=48, color=THEME_PRIMARY)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        tagline = Text("How AI Changed Everything", font_size=28, color=GRAY)
        tagline.next_to(subtitle, DOWN, buff=1)
        
        # Decorative elements
        left_line = Line(LEFT * 5, LEFT * 2, color=THEME_PRIMARY, stroke_width=2)
        right_line = Line(RIGHT * 2, RIGHT * 5, color=THEME_PRIMARY, stroke_width=2)
        left_line.next_to(subtitle, LEFT, buff=0.3)
        right_line.next_to(subtitle, RIGHT, buff=0.3)
        
        self.play(
            Write(title, run_time=1.5),
        )
        self.play(
            FadeIn(subtitle, shift=UP * 0.5),
            Create(left_line),
            Create(right_line),
        )
        self.play(FadeIn(tagline, shift=UP * 0.3))
        self.next_slide()
        
        # ============ SLIDE 2: The ChatGPT Moment ============
        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            FadeOut(tagline),
            FadeOut(left_line),
            FadeOut(right_line),
        )
        
        # Date banner
        date_box = Rectangle(width=5, height=0.8, color=THEME_SECONDARY, fill_opacity=0.2)
        date_text = Text("November 30, 2022", font_size=28, color=THEME_SECONDARY)
        date_group = VGroup(date_box, date_text).to_edge(UP, buff=0.5)
        
        chatgpt_title = Text("ChatGPT Launches", font_size=56, color=WHITE)
        chatgpt_title.next_to(date_group, DOWN, buff=0.8)
        
        # Key stats
        stat1_num = Text("100M", font_size=72, color=THEME_PRIMARY)
        stat1_label = Text("users in 2 months", font_size=24, color=GRAY)
        stat1 = VGroup(stat1_num, stat1_label).arrange(DOWN, buff=0.2)
        
        stat2_num = Text("#1", font_size=72, color=THEME_ACCENT)
        stat2_label = Text("fastest-growing app\nin history", font_size=24, color=GRAY)
        stat2 = VGroup(stat2_num, stat2_label).arrange(DOWN, buff=0.2)
        
        stats = VGroup(stat1, stat2).arrange(RIGHT, buff=2)
        stats.next_to(chatgpt_title, DOWN, buff=1)
        
        impact_text = Text(
            '"AI\'s iPhone moment"',
            font_size=32,
            color=THEME_SECONDARY,
            slant=ITALIC
        )
        impact_text.to_edge(DOWN, buff=1)
        
        self.play(FadeIn(date_group))
        self.play(Write(chatgpt_title))
        self.play(
            LaggedStart(
                FadeIn(stat1, shift=UP * 0.5),
                FadeIn(stat2, shift=UP * 0.5),
                lag_ratio=0.3
            )
        )
        self.play(FadeIn(impact_text))
        self.next_slide()
        
        # ============ SLIDE 3: GPT-4 Changes Everything ============
        self.play(
            FadeOut(date_group),
            FadeOut(chatgpt_title),
            FadeOut(stats),
            FadeOut(impact_text),
        )
        
        # New date
        date_box2 = Rectangle(width=4, height=0.8, color=THEME_SECONDARY, fill_opacity=0.2)
        date_text2 = Text("March 14, 2023", font_size=28, color=THEME_SECONDARY)
        date_group2 = VGroup(date_box2, date_text2).to_edge(UP, buff=0.5)
        
        gpt4_title = Text("GPT-4 Arrives", font_size=56, color=WHITE)
        gpt4_title.next_to(date_group2, DOWN, buff=0.6)
        
        # Capabilities as cards
        cap1 = VGroup(
            Circle(radius=0.4, color=THEME_PRIMARY, fill_opacity=0.3),
            Text("Multimodal", font_size=20, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        cap2 = VGroup(
            Circle(radius=0.4, color=THEME_ACCENT, fill_opacity=0.3),
            Text("Bar Exam:\nTop 10%", font_size=20, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        cap3 = VGroup(
            Circle(radius=0.4, color=THEME_SECONDARY, fill_opacity=0.3),
            Text("82% Safer", font_size=20, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        cap4 = VGroup(
            Circle(radius=0.4, color=THEME_HIGHLIGHT, fill_opacity=0.3),
            Text("40% More\nFactual", font_size=20, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        caps = VGroup(cap1, cap2, cap3, cap4).arrange(RIGHT, buff=1)
        caps.next_to(gpt4_title, DOWN, buff=1)
        
        breakthrough = Text(
            "The first truly capable AI model",
            font_size=28,
            color=GRAY
        )
        breakthrough.to_edge(DOWN, buff=1.5)
        
        self.play(FadeIn(date_group2))
        self.play(Write(gpt4_title))
        self.play(
            LaggedStart(
                *[GrowFromCenter(cap) for cap in caps],
                lag_ratio=0.2
            ),
            run_time=2
        )
        self.play(FadeIn(breakthrough))
        self.next_slide()
        
        # Clear for Act 2
        self.play(
            FadeOut(date_group2),
            FadeOut(gpt4_title),
            FadeOut(caps),
            FadeOut(breakthrough),
        )
        
        # ================================================================
        # ACT 2: THE EXPLOSION
        # ================================================================
        
        # ============ SLIDE 4: The Foundation Model Race ============
        act2_title = Text("The Model Race", font_size=56, color=WHITE)
        act2_title.to_edge(UP, buff=0.5)
        
        # Timeline
        timeline_line = Line(LEFT * 5.5, RIGHT * 5.5, color=GRAY, stroke_width=2)
        timeline_line.shift(DOWN * 0.5)
        
        # Year markers
        years = ["2023", "2024", "2025", "2026"]
        year_positions = [-4, -1.3, 1.4, 4.1]
        year_markers = VGroup()
        for year, pos in zip(years, year_positions):
            dot = Dot(point=[pos, -0.5, 0], color=THEME_PRIMARY, radius=0.1)
            label = Text(year, font_size=18, color=GRAY)
            label.next_to(dot, DOWN, buff=0.2)
            year_markers.add(VGroup(dot, label))
        
        # Company tracks
        openai_label = Text("OpenAI", font_size=20, color=THEME_HIGHLIGHT)
        openai_label.move_to([-6, 0.8, 0])
        openai_models = ["GPT-4", "GPT-4o", "GPT-5", "GPT-5.2"]
        openai_dots = VGroup()
        for i, (model, pos) in enumerate(zip(openai_models, year_positions)):
            dot = Circle(radius=0.25, color=THEME_HIGHLIGHT, fill_opacity=0.7)
            dot.move_to([pos, 0.8, 0])
            label = Text(model, font_size=14, color=WHITE)
            label.next_to(dot, UP, buff=0.15)
            openai_dots.add(VGroup(dot, label))
        
        anthropic_label = Text("Anthropic", font_size=20, color=THEME_PRIMARY)
        anthropic_label.move_to([-6, -1.8, 0])
        anthropic_models = ["Claude 2", "Claude 3", "Claude 3.5", "Opus 4.5"]
        anthropic_dots = VGroup()
        for i, (model, pos) in enumerate(zip(anthropic_models, year_positions)):
            dot = Circle(radius=0.25, color=THEME_PRIMARY, fill_opacity=0.7)
            dot.move_to([pos, -1.8, 0])
            label = Text(model, font_size=14, color=WHITE)
            label.next_to(dot, DOWN, buff=0.15)
            anthropic_dots.add(VGroup(dot, label))
        
        google_label = Text("Google", font_size=20, color=THEME_ACCENT)
        google_label.move_to([-6, -3, 0])
        google_models = ["Gemini", "Gemini Ultra", "Gemini 2", "Gemini 3"]
        google_dots = VGroup()
        for i, (model, pos) in enumerate(zip(google_models, year_positions)):
            dot = Circle(radius=0.25, color=THEME_ACCENT, fill_opacity=0.7)
            dot.move_to([pos, -3, 0])
            label = Text(model, font_size=14, color=WHITE)
            label.next_to(dot, DOWN, buff=0.15)
            google_dots.add(VGroup(dot, label))
        
        self.play(Write(act2_title))
        self.play(Create(timeline_line))
        self.play(LaggedStart(*[FadeIn(ym) for ym in year_markers], lag_ratio=0.1))
        
        self.play(FadeIn(openai_label))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in openai_dots], lag_ratio=0.2))
        
        self.play(FadeIn(anthropic_label))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in anthropic_dots], lag_ratio=0.2))
        
        self.play(FadeIn(google_label))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in google_dots], lag_ratio=0.2))
        
        self.next_slide()
        
        # ============ SLIDE 5: Images Come Alive ============
        self.play(
            FadeOut(act2_title),
            FadeOut(timeline_line),
            FadeOut(year_markers),
            FadeOut(openai_label), FadeOut(openai_dots),
            FadeOut(anthropic_label), FadeOut(anthropic_dots),
            FadeOut(google_label), FadeOut(google_dots),
        )
        
        images_title = Text("AI Creates Images", font_size=56, color=WHITE)
        images_title.to_edge(UP, buff=0.5)
        
        # Represent image gen tools as artistic shapes
        dalle_group = VGroup(
            Square(side_length=1.5, color=THEME_ACCENT, fill_opacity=0.6),
            Text("DALL-E", font_size=20, color=WHITE)
        ).arrange(DOWN, buff=0.3)
        
        midjourney_group = VGroup(
            RegularPolygon(n=6, color=THEME_PRIMARY, fill_opacity=0.6).scale(0.9),
            Text("Midjourney", font_size=20, color=WHITE)
        ).arrange(DOWN, buff=0.3)
        
        stable_group = VGroup(
            Circle(radius=0.75, color=THEME_SECONDARY, fill_opacity=0.6),
            Text("Stable\nDiffusion", font_size=20, color=WHITE)
        ).arrange(DOWN, buff=0.3)
        
        image_tools = VGroup(dalle_group, midjourney_group, stable_group).arrange(RIGHT, buff=1.5)
        image_tools.move_to(ORIGIN)
        
        image_stat = Text(
            "Text to photorealistic images in seconds",
            font_size=24,
            color=GRAY
        )
        image_stat.to_edge(DOWN, buff=1)
        
        self.play(Write(images_title))
        self.play(
            LaggedStart(
                *[DrawBorderThenFill(tool) for tool in image_tools],
                lag_ratio=0.3
            ),
            run_time=2
        )
        self.play(FadeIn(image_stat))
        self.next_slide()
        
        # ============ SLIDE 6: Video Generation ============
        self.play(
            FadeOut(images_title),
            FadeOut(image_tools),
            FadeOut(image_stat),
        )
        
        video_title = Text("AI Creates Video", font_size=56, color=WHITE)
        video_title.to_edge(UP, buff=0.5)
        
        # Sora announcement
        sora_box = RoundedRectangle(
            width=8, height=3,
            corner_radius=0.3,
            color=THEME_HIGHLIGHT,
            fill_opacity=0.1
        )
        sora_name = Text("Sora", font_size=48, color=THEME_HIGHLIGHT)
        sora_date = Text("December 2024", font_size=24, color=GRAY)
        sora_desc = Text("Text to video • Up to 20 seconds • 1080p", font_size=20, color=WHITE)
        
        sora_content = VGroup(sora_name, sora_date, sora_desc).arrange(DOWN, buff=0.3)
        sora_group = VGroup(sora_box, sora_content)
        sora_group.move_to(ORIGIN).shift(UP * 0.3)
        
        # Other tools
        other_video = Text(
            "Also: Runway • Kling • Pika • Google Veo",
            font_size=20,
            color=GRAY
        )
        other_video.to_edge(DOWN, buff=1)
        
        self.play(Write(video_title))
        self.play(
            FadeIn(sora_box),
            Write(sora_name),
        )
        self.play(
            FadeIn(sora_date),
            FadeIn(sora_desc),
        )
        self.play(FadeIn(other_video))
        self.next_slide()
        
        # ============ SLIDE 7: AI Learns to Code ============
        self.play(
            FadeOut(video_title),
            FadeOut(sora_group),
            FadeOut(other_video),
        )
        
        code_title = Text("AI Writes Code", font_size=56, color=WHITE)
        code_title.to_edge(UP, buff=0.5)
        
        # Big stat
        dev_stat = Text("85%", font_size=96, color=THEME_ACCENT)
        dev_label = Text("of developers now use AI coding tools", font_size=24, color=GRAY)
        dev_group = VGroup(dev_stat, dev_label).arrange(DOWN, buff=0.3)
        dev_group.move_to(UP * 0.5)
        
        # Tool logos as code brackets
        cursor_tool = VGroup(
            Text("</>", font_size=36, color=THEME_PRIMARY),
            Text("Cursor", font_size=18, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        copilot_tool = VGroup(
            Text("</>", font_size=36, color=THEME_SECONDARY),
            Text("Copilot", font_size=18, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        devin_tool = VGroup(
            Text("</>", font_size=36, color=THEME_HIGHLIGHT),
            Text("Devin", font_size=18, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        claude_tool = VGroup(
            Text("</>", font_size=36, color=THEME_ACCENT),
            Text("Claude Code", font_size=18, color=WHITE)
        ).arrange(DOWN, buff=0.2)
        
        tools_row = VGroup(cursor_tool, copilot_tool, devin_tool, claude_tool).arrange(RIGHT, buff=1)
        tools_row.to_edge(DOWN, buff=1.5)
        
        self.play(Write(code_title))
        self.play(
            Write(dev_stat),
            FadeIn(dev_label),
        )
        self.play(
            LaggedStart(
                *[FadeIn(tool, shift=UP * 0.3) for tool in tools_row],
                lag_ratio=0.15
            )
        )
        self.next_slide()
        
        # Clear for Act 3
        self.play(
            FadeOut(code_title),
            FadeOut(dev_group),
            FadeOut(tools_row),
        )
        
        # ================================================================
        # ACT 3: THE BUSINESS
        # ================================================================
        
        # ============ SLIDE 8: The Giants ============
        giants_title = Text("The AI Giants", font_size=56, color=WHITE)
        giants_title.to_edge(UP, buff=0.5)
        
        # OpenAI card
        openai_card = RoundedRectangle(width=5, height=3.5, corner_radius=0.2, color=THEME_HIGHLIGHT, fill_opacity=0.15)
        openai_name = Text("OpenAI", font_size=32, color=THEME_HIGHLIGHT)
        openai_val = Text("$157B", font_size=48, color=WHITE)
        openai_date = Text("Oct 2024", font_size=18, color=GRAY)
        openai_investors = Text("Microsoft • Nvidia", font_size=16, color=GRAY)
        openai_content = VGroup(openai_name, openai_val, openai_date, openai_investors).arrange(DOWN, buff=0.25)
        openai_full = VGroup(openai_card, openai_content)
        
        # Anthropic card
        anthropic_card = RoundedRectangle(width=5, height=3.5, corner_radius=0.2, color=THEME_PRIMARY, fill_opacity=0.15)
        anthropic_name = Text("Anthropic", font_size=32, color=THEME_PRIMARY)
        anthropic_val = Text("$61.5B", font_size=48, color=WHITE)
        anthropic_date = Text("Mar 2025", font_size=18, color=GRAY)
        anthropic_investors = Text("Amazon • Google", font_size=16, color=GRAY)
        anthropic_content = VGroup(anthropic_name, anthropic_val, anthropic_date, anthropic_investors).arrange(DOWN, buff=0.25)
        anthropic_full = VGroup(anthropic_card, anthropic_content)
        
        cards = VGroup(openai_full, anthropic_full).arrange(RIGHT, buff=1)
        cards.move_to(DOWN * 0.3)
        
        self.play(Write(giants_title))
        self.play(
            FadeIn(openai_card),
            Write(openai_name),
        )
        self.play(
            Write(openai_val),
            FadeIn(openai_date),
            FadeIn(openai_investors),
        )
        self.play(
            FadeIn(anthropic_card),
            Write(anthropic_name),
        )
        self.play(
            Write(anthropic_val),
            FadeIn(anthropic_date),
            FadeIn(anthropic_investors),
        )
        self.next_slide()
        
        # ============ SLIDE 9: Funding Frenzy ============
        self.play(
            FadeOut(giants_title),
            FadeOut(cards),
        )
        
        funding_title = Text("The Funding Frenzy", font_size=56, color=WHITE)
        funding_title.to_edge(UP, buff=0.5)
        
        # Big percentage
        vc_stat = Text("~50%", font_size=120, color=THEME_SECONDARY)
        vc_label = Text("of all US venture capital\nnow goes to AI startups", font_size=28, color=WHITE)
        vc_group = VGroup(vc_stat, vc_label).arrange(DOWN, buff=0.5)
        vc_group.move_to(ORIGIN)
        
        # Decorative coins/circles
        coins = VGroup(*[
            Circle(radius=0.2, color=THEME_SECONDARY, fill_opacity=0.3 + i * 0.1)
            for i in range(5)
        ])
        for i, coin in enumerate(coins):
            coin.move_to([3 + i * 0.5, -2 + i * 0.3, 0])
        
        self.play(Write(funding_title))
        self.play(Write(vc_stat))
        self.play(FadeIn(vc_label))
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in coins], lag_ratio=0.1))
        self.next_slide()
        
        # Clear for Act 4
        self.play(
            FadeOut(funding_title),
            FadeOut(vc_group),
            FadeOut(coins),
        )
        
        # ================================================================
        # ACT 4: THE FUTURE
        # ================================================================
        
        # ============ SLIDE 10: Year of the Agent ============
        agent_title = Text("2026: Year of the Agent", font_size=52, color=WHITE)
        agent_title.to_edge(UP, buff=0.5)
        
        # Agent visualization - central brain with connections
        agent_core = Circle(radius=0.8, color=THEME_ACCENT, fill_opacity=0.5)
        agent_label = Text("AI\nAgent", font_size=20, color=WHITE)
        agent_center = VGroup(agent_core, agent_label)
        
        # Connected capabilities
        cap_positions = [UP * 2, RIGHT * 2.5, DOWN * 2, LEFT * 2.5]
        cap_names = ["Plan", "Execute", "Learn", "Adapt"]
        cap_colors = [THEME_PRIMARY, THEME_SECONDARY, THEME_HIGHLIGHT, THEME_ACCENT]
        
        capabilities = VGroup()
        lines = VGroup()
        for pos, name, color in zip(cap_positions, cap_names, cap_colors):
            cap_circle = Circle(radius=0.4, color=color, fill_opacity=0.6)
            cap_text = Text(name, font_size=16, color=WHITE)
            cap = VGroup(cap_circle, cap_text)
            cap.move_to(pos)
            capabilities.add(cap)
            
            line = Line(agent_core.get_center(), pos, color=color, stroke_width=2)
            lines.add(line)
        
        agent_desc = Text(
            "Autonomous • Multi-step reasoning • Human oversight",
            font_size=22,
            color=GRAY
        )
        agent_desc.to_edge(DOWN, buff=0.8)
        
        self.play(Write(agent_title))
        self.play(GrowFromCenter(agent_center))
        self.play(
            LaggedStart(*[Create(l) for l in lines], lag_ratio=0.15),
            LaggedStart(*[FadeIn(c, scale=0.5) for c in capabilities], lag_ratio=0.15),
        )
        self.play(FadeIn(agent_desc))
        self.next_slide()
        
        # ============ SLIDE 11: What's Next ============
        self.play(
            FadeOut(agent_title),
            FadeOut(agent_center),
            FadeOut(capabilities),
            FadeOut(lines),
            FadeOut(agent_desc),
        )
        
        future_title = Text("What's Next?", font_size=56, color=WHITE)
        future_title.to_edge(UP, buff=0.5)
        
        # Timeline arrow pointing right
        future_arrow = Arrow(LEFT * 4, RIGHT * 4, color=THEME_PRIMARY, stroke_width=3)
        future_arrow.shift(DOWN * 0.3)
        
        # Milestones on the arrow
        milestone1 = VGroup(
            Text("2027-2030", font_size=18, color=THEME_SECONDARY),
            Text("AGI?", font_size=28, color=WHITE)
        ).arrange(DOWN, buff=0.1)
        milestone1.next_to(future_arrow.get_start(), UP, buff=0.3).shift(RIGHT * 1)
        
        milestone2 = VGroup(
            Text("Physical AI", font_size=18, color=THEME_ACCENT),
            Text("Robots", font_size=28, color=WHITE)
        ).arrange(DOWN, buff=0.1)
        milestone2.move_to(future_arrow.get_center() + UP * 1)
        
        milestone3 = VGroup(
            Text("Unlimited", font_size=18, color=THEME_HIGHLIGHT),
            Text("Context", font_size=28, color=WHITE)
        ).arrange(DOWN, buff=0.1)
        milestone3.next_to(future_arrow.get_end(), UP, buff=0.3).shift(LEFT * 1)
        
        prediction = Text(
            '"AI will be the most transformative technology in human history"',
            font_size=22,
            color=GRAY,
            slant=ITALIC
        )
        prediction.to_edge(DOWN, buff=1)
        
        self.play(Write(future_title))
        self.play(GrowArrow(future_arrow))
        self.play(
            LaggedStart(
                FadeIn(milestone1, shift=DOWN * 0.3),
                FadeIn(milestone2, shift=DOWN * 0.3),
                FadeIn(milestone3, shift=DOWN * 0.3),
                lag_ratio=0.3
            )
        )
        self.play(FadeIn(prediction))
        self.next_slide()
        
        # ============ SLIDE 12: Conclusion ============
        self.play(
            FadeOut(future_title),
            FadeOut(future_arrow),
            FadeOut(milestone1),
            FadeOut(milestone2),
            FadeOut(milestone3),
            FadeOut(prediction),
        )
        
        # Final message
        conclusion1 = Text("We're not just using AI...", font_size=44, color=WHITE)
        conclusion2 = Text("We're collaborating with it.", font_size=44, color=THEME_ACCENT)
        conclusion_group = VGroup(conclusion1, conclusion2).arrange(DOWN, buff=0.5)
        
        # Decorative particles
        particles = VGroup()
        for _ in range(20):
            p = Dot(
                point=[
                    np.random.uniform(-6, 6),
                    np.random.uniform(-3, 3),
                    0
                ],
                radius=np.random.uniform(0.02, 0.08),
                color=np.random.choice([THEME_PRIMARY, THEME_ACCENT, THEME_SECONDARY]),
                fill_opacity=0.6
            )
            particles.add(p)
        
        thank_you = Text("Thank You", font_size=36, color=GRAY)
        thank_you.to_edge(DOWN, buff=1)
        
        self.play(
            LaggedStart(*[FadeIn(p, scale=0.5) for p in particles], lag_ratio=0.02),
            run_time=1
        )
        self.play(Write(conclusion1))
        self.play(Write(conclusion2))
        self.play(FadeIn(thank_you))
        self.next_slide()


class ExamplePresentation(Slide):
    def construct(self):
        # ============ SLIDE 1: Title ============
        title = Text("Welcome to Manim Slides!", font_size=48)
        subtitle = Text("Press → to advance", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title), FadeIn(subtitle, shift=UP))
        self.next_slide()  # Pause here - wait for user input

        # ============ SLIDE 2: Introduce Shapes ============
        self.play(FadeOut(subtitle), title.animate.to_edge(UP))
        
        circle = Circle(radius=1, color=BLUE, fill_opacity=0.5)
        square = Square(side_length=2, color=GREEN, fill_opacity=0.5)
        triangle = Triangle(color=RED, fill_opacity=0.5)
        
        shapes = VGroup(circle, square, triangle).arrange(RIGHT, buff=1)
        
        shape_labels = VGroup(
            Text("Circle", font_size=20).next_to(circle, DOWN),
            Text("Square", font_size=20).next_to(square, DOWN),
            Text("Triangle", font_size=20).next_to(triangle, DOWN),
        )
        
        self.play(
            DrawBorderThenFill(circle),
            DrawBorderThenFill(square),
            DrawBorderThenFill(triangle),
            run_time=2
        )
        self.play(FadeIn(shape_labels))
        self.next_slide()  # Pause

        # ============ SLIDE 3: Transformations ============
        transform_title = Text("Transformations", font_size=36)
        self.play(
            ReplacementTransform(title, transform_title.to_edge(UP)),
            FadeOut(shape_labels)
        )
        
        self.play(
            Rotate(circle, angle=2 * PI),
            square.animate.rotate(PI / 4),
            triangle.animate.scale(1.5),
            run_time=1.5
        )
        self.next_slide()  # Pause

        # ============ SLIDE 4: Looping Animation ============
        loop_label = Text("This animation loops!", font_size=24, color=YELLOW)
        loop_label.to_edge(DOWN)
        self.play(FadeIn(loop_label))
        
        self.next_slide(loop=True)  # Start looping slide
        self.play(
            circle.animate.shift(UP),
            square.animate.shift(DOWN),
            triangle.animate.shift(LEFT),
            run_time=0.5
        )
        self.play(
            circle.animate.shift(DOWN),
            square.animate.shift(UP),
            triangle.animate.shift(RIGHT),
            run_time=0.5
        )
        self.next_slide()  # End loop, continue to next slide

        # ============ SLIDE 5: Colors & Gradients ============
        self.play(
            FadeOut(shapes),
            FadeOut(transform_title),
            FadeOut(loop_label)
        )
        
        colors_title = Text("Colors & Gradients", font_size=36).to_edge(UP)
        
        # Create colorful circles
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        circles = VGroup(*[
            Circle(radius=0.4, color=c, fill_opacity=0.8)
            for c in colors
        ]).arrange(RIGHT, buff=0.3)
        
        self.play(Write(colors_title))
        self.play(LaggedStart(*[GrowFromCenter(c) for c in circles], lag_ratio=0.2))
        
        # Animate color wave
        self.play(
            *[c.animate.shift(UP * 0.5) for c in circles[::2]],
            *[c.animate.shift(DOWN * 0.5) for c in circles[1::2]],
            run_time=0.5
        )
        self.play(
            *[c.animate.shift(DOWN * 0.5) for c in circles[::2]],
            *[c.animate.shift(UP * 0.5) for c in circles[1::2]],
            run_time=0.5
        )
        self.next_slide()  # Pause

        # ============ SLIDE 6: Conclusion ============
        self.play(
            FadeOut(colors_title),
            FadeOut(circles)
        )
        
        thanks = Text("Thanks for watching!", font_size=48, color=YELLOW)
        self.play(FadeIn(thanks, scale=0.5))
        
        controls = VGroup(
            Text("Controls:", font_size=20, color=GRAY),
            Text("→ / Space: Next slide", font_size=18),
            Text("←: Previous slide", font_size=18),
            Text("Q: Quit", font_size=18),
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(DOWN)
        
        self.play(FadeIn(controls))
        self.next_slide()  # Final pause
