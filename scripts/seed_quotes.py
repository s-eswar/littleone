# -*- coding: utf-8 -*-
import json
import os

SEED_DATA = {
    "Overwhelmed": {
        "label": "😥 Overwhelmed",
        "context_prompt": "When feelings of duty & expectation weigh heavily...",
        "default_img": "https://images.unsplash.com/photo-1518531933037-91b2f5f229cc?auto=format&fit=crop&w=800&q=80",
        "default_accent": "rgba(220, 160, 120, 0.4)",
        "quotes": [
            {
                "t": "Focus on Action, Not Outcomes",
                "s": "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन।",
                "tr": "You have a right to action, but not to its fruits.",
                "src": "Bhagavad Gita 2.47",
                "g": "Release the weight of controlling every outcome—focus purely on loving presence."
            },
            {
                "t": "Surrender to the Flow",
                "s": "मयि सर्वाणि कर्माणि सन्न्यस्याध्यात्मचेतसा।",
                "tr": "Surrender all actions to the Supreme with a serene mind.",
                "src": "Bhagavad Gita 3.30",
                "g": "You do not have to carry the entire world alone. Trust the natural flow."
            },
            {
                "t": "Tranquility in the Self",
                "s": "जितात्मनः प्रशान्तस्य परमात्मा समाहितः।",
                "tr": "For one who has mastered the mind, absolute peace is attained.",
                "src": "Bhagavad Gita 6.7",
                "g": "When noise surrounds you, return to the quiet anchor inside."
            },
            {
                "t": "Unattached Work",
                "s": "मत्कर्मकृन्मत्परमो मद्भक्तः सङ्गवर्जितः।",
                "tr": "Perform duties without anxiety or selfish attachment.",
                "src": "Bhagavad Gita 11.55",
                "g": "Nourishing life is your highest sacred work—do it with gentle ease."
            },
            {
                "t": "Steady Strength",
                "s": "स्थिरबुद्धिरसम्मूढो ब्रह्मविद् ब्रह्मणि स्थितः।",
                "tr": "One with steady intellect rests undisturbed in supreme truth.",
                "src": "Bhagavad Gita 5.20",
                "g": "Your mind can remain balanced even when daily tasks feel heavy."
            },
            {
                "t": "The Inner Shelter",
                "s": "सर्वधर्मान्परित्यज्य मामेकं शरणं व्रज।",
                "tr": "Relinquish all anxieties and take refuge in Me alone.",
                "src": "Bhagavad Gita 18.66",
                "g": "Let go of artificial perfection. You are doing enough."
            },
            {
                "t": "Wisdom Over Duty",
                "s": "श्रेयान्द्रव्यमयाद्यज्ञाज्ज्ञानयज्ञः परन्तप।",
                "tr": "The offering of wisdom is higher than mere mechanical sacrifice.",
                "src": "Bhagavad Gita 4.33",
                "g": "Prioritize peace of mind over a endlessly growing to-do list."
            },
            {
                "t": "The Self-Sustaining Soul",
                "s": "यस्त्वात्मरतिरेव स्यादात्मतृप्तश्च मानवः।",
                "tr": "One who finds joy in the Self is truly fulfilled.",
                "src": "Bhagavad Gita 3.17",
                "g": "Your contentment overflows to nourish the life growing within you."
            },
            {
                "t": "Grace in Simplicity",
                "s": "पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति।",
                "tr": "A simple leaf, flower, fruit, or water offered with love is complete.",
                "src": "Bhagavad Gita 9.26",
                "g": "Grand gestures aren't needed—small acts of care carry infinite love."
            },
            {
                "t": "Unshakable Core",
                "s": "नैनं छिन्दन्ति शस्त्राणि नैनं दहति पावकः।",
                "tr": "The spirit cannot be cut, burned, or weighed down.",
                "src": "Bhagavad Gita 2.23",
                "g": "Your inner energy is resilient and unaffected by temporary overwhelm."
            }
        ]
    },
    "Anxious": {
        "label": "😰 Anxious & Fearful",
        "context_prompt": "When life feels unpredictable or worries arise...",
        "default_img": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=800&q=80",
        "default_accent": "rgba(180, 140, 210, 0.4)",
        "quotes": [
            {
                "t": "Passing Seasons",
                "s": "मात्रास्पर्शास्तु कौन्तेय शीतोष्णसुखदुःखदाः।",
                "tr": "Pleasure and pain come and go like passing seasons.",
                "src": "Bhagavad Gita 2.14",
                "g": "Anxious waves pass—your inner core remains steady and safe."
            },
            {
                "t": "Innate Fearlessness",
                "s": "अभयं सत्त्वसंशुद्धिर्ज्ञानयोगव्यवस्थितिः।",
                "tr": "Fearlessness and purity of heart are the highest virtues.",
                "src": "Bhagavad Gita 16.1",
                "g": "Courage is not the absence of fear, but trusting your inner strength."
            },
            {
                "t": "Light Out of Darkness",
                "s": "तमसो मा ज्योतिर्गमय।",
                "tr": "Lead me from darkness and doubt into clarity and light.",
                "src": "Brihadaranyaka Upanishad 1.3.28",
                "g": "Trust that clarity will always follow moments of uncertainty."
            },
            {
                "t": "Protection in Harmony",
                "s": "योगक्षेमं वहाम्यहम्।",
                "tr": "I carry what you lack and preserve what you have.",
                "src": "Bhagavad Gita 9.22",
                "g": "Universal intelligence is protecting and sustaining both of you."
            },
            {
                "t": "The Mind as Friend",
                "s": "बन्धुरात्मात्मनस्तस्य येनैवात्मैवात्मना जितः।",
                "tr": "For one who has mastered it, the mind is the greatest friend.",
                "src": "Bhagavad Gita 6.6",
                "g": "Gently redirect fearful thoughts back to your calm breathing."
            },
            {
                "t": "Unmoved by Fear",
                "s": "दुःखेष््वनुद्विग्नमनाः सुखेषु विगतस्पृहः।",
                "tr": "Unshaken in adversity and free from lingering anxiety.",
                "src": "Bhagavad Gita 2.56",
                "g": "You have a quiet sanctuary within that fear cannot touch."
            },
            {
                "t": "Immortal Presence",
                "s": "अच्छेद्योऽयमदाह्योऽयमक्लेद्योऽशोष्य एव च।",
                "tr": "Everlasting, all-pervading, calm, and unmovable.",
                "src": "Bhagavad Gita 2.24",
                "g": "Remember the eternal life force nurturing your child."
            },
            {
                "t": "Beyond Illusion",
                "s": "नासतो विद्यते भावो नाभावो विद्यते सत।",
                "tr": "The unreal has no permanence; the real never ceases to be.",
                "src": "Bhagavad Gita 2.16",
                "g": "Worries are temporary thoughts, not fixed reality."
            },
            {
                "t": "Faith in the Unseen",
                "s": "श्रद्धावाँल्लभते ज्ञानं तत्परः संयतेन्द्रियः।",
                "tr": "One with devotion and self-mastery attains deep knowledge.",
                "src": "Bhagavad Gita 4.39",
                "g": "Trust your body's wisdom to guide you step by step."
            },
            {
                "t": "Ever Present Peace",
                "s": "शान्तिर्निर्वाणपरमां मत्संस्थामधिगच्छति।",
                "tr": "Attain the supreme peace that abides within.",
                "src": "Bhagavad Gita 6.15",
                "g": "Inhale tranquility; exhale every lingering tension."
            }
        ]
    },
    "Exhausted": {
        "label": "😴 Exhausted & Tired",
        "context_prompt": "When your body feels drained and needs compassion...",
        "default_img": "https://images.unsplash.com/photo-1518241353330-0f7941c2d9b5?auto=format&fit=crop&w=800&q=80",
        "default_accent": "rgba(140, 180, 210, 0.4)",
        "quotes": [
            {
                "t": "Honor Your Rest",
                "s": "उद्धरेदात्मनात्मानं नात्मानमवसादयेत्।",
                "tr": "Elevate yourself through care; never degrade or drain yourself.",
                "src": "Bhagavad Gita 6.5",
                "g": "Rest is not laziness—it is a sacred biological necessity."
            },
            {
                "t": "Balanced Living",
                "s": "युक्ताहारविहारस्य युक्तचेष्टस्य कर्मसु।",
                "tr": "Harmony belongs to one who is temperate in food, rest, and work.",
                "src": "Bhagavad Gita 6.17",
                "g": "Give yourself unconditional permission to pause and recharge."
            },
            {
                "t": "The Eternal Energy",
                "s": "अजो नित्यः शाश्वतोऽयं पुराणो।",
                "tr": "Unborn, eternal, ever-existing, and primeval.",
                "src": "Bhagavad Gita 2.20",
                "g": "When your physical energy dips, lean on the infinite energy of life."
            },
            {
                "t": "Sanctuary of Rest",
                "s": "यदा संहरते चायं कूर्मोऽङ्गानीव सर्वशः।",
                "tr": "As a tortoise draws its limbs within, withdraw your senses to rest.",
                "src": "Bhagavad Gita 2.58",
                "g": "Close your eyes and draw your attention inward to rest completely."
            },
            {
                "t": "Renewed Vigor",
                "s": "तेषां सततयुक्तानां भजतां प्रीतिपूर्वकम्।",
                "tr": "To those ever devoted with love, divine understanding is granted.",
                "src": "Bhagavad Gita 10.10",
                "g": "Quiet stillness replenishes both mind and spirit."
            },
            {
                "t": "Gently Settle",
                "s": "शनैः शनैरुपरमेद् बुद्ध्या धृतिगृहीतया।",
                "tr": "Gradually, step by step, let the mind attain quietude.",
                "src": "Bhagavad Gita 6.25",
                "g": "Do not rush. Take this moment one gentle breath at a time."
            },
            {
                "t": "Purity of Rest",
                "s": "सत्त्वात्सञ्जायते ज्ञानं रजसो लोभ एव च।",
                "tr": "From balance arises wisdom; from restless strain arises fatigue.",
                "src": "Bhagavad Gita 14.17",
                "g": "Choose quiet balance over restless busyness today."
            },
            {
                "t": "The Source of Strength",
                "s": "बलं बलवतां चाहं कामरागविवर्जितम्।",
                "tr": "I am the strength of the strong, free from selfish passion.",
                "src": "Bhagavad Gita 7.11",
                "g": "True strength includes knowing when to lie down and heal."
            },
            {
                "t": "Sacred Pause",
                "s": "नहि कश्चित्क्षणमपि जातु तिष्ठत्यकर्मकृत्।",
                "tr": "Even in physical stillness, nature quietly works its wonder.",
                "src": "Bhagavad Gita 3.5",
                "g": "Even when you are resting, your body is creating a miracle."
            },
            {
                "t": "Quiet Confidence",
                "s": "उदासीनवदासीनो गुणैर्यो न विचाल्यते।",
                "tr": "Seated neutral and tranquil, undisturbed by external shifts.",
                "src": "Bhagavad Gita 14.23",
                "g": "Allow tiring demands to fall away. Rest deeply."
            }
        ]
    },
    "Grateful": {
        "label": "🥰 Blessed & Grateful",
        "context_prompt": "When your heart is full of joy and connection...",
        "default_img": "https://images.unsplash.com/photo-1499209974431-9dddcece7f88?auto=format&fit=crop&w=800&q=80",
        "default_accent": "rgba(240, 180, 100, 0.4)",
        "quotes": [
            {
                "t": "Divine Joy",
                "s": "आनन्दाद्ध्येव खल्विमानी भूतानि जायन्ते।",
                "tr": "From pure cosmic joy all beings are born and sustained.",
                "src": "Taittiriya Upanishad 3.6",
                "g": "Savor this warmth. The bond you feel is cosmic joy manifest."
            },
            {
                "t": "Thread of Unity",
                "s": "मयि सर्वमिदं प्रोतं सूत्रे मणिगणा इव।",
                "tr": "All things are connected on Me like pearls on a thread.",
                "src": "Bhagavad Gita 7.7",
                "g": "Feel your deep connection to the lineage of life and motherhood."
            },
            {
                "t": "Light of Life",
                "s": "यदादित्यगतं तेजो जगद्भासयतेऽखिलम्।",
                "tr": "The radiance that illuminates the entire universe stems from truth.",
                "src": "Bhagavad Gita 15.12",
                "g": "Your gratitude radiates warmth and wellbeing to your baby."
            },
            {
                "t": "Fullness of Being",
                "s": "ॐ पूर्णमदः पूर्णमिदं पूर्णात्पूर्णमुदच्यते।",
                "tr": "That is whole, this is whole; from fullness, fullness emerges.",
                "src": "Isha Upanishad 1.1",
                "g": "You lack nothing. This moment is complete and abundant."
            },
            {
                "t": "The Loving Offering",
                "s": "यो मे भक्त्या प्रयच्छति तदहं भक्तिपहृतमश्नामि।",
                "tr": "What is offered with pure love is accepted with joy.",
                "src": "Bhagavad Gita 9.26",
                "g": "Your everyday care is an offering of profound love."
            },
            {
                "t": "Inner Illumination",
                "s": "तेषामेवानुकम्पार्थमहमज्ञानजं तमः।",
                "tr": "Out of compassion, divine light destroys all darkness.",
                "src": "Bhagavad Gita 10.11",
                "g": "Gratitude brings immediate light and warmth into your heart."
            },
            {
                "t": "Sustained by Wonder",
                "s": "आश्चर्यवत्पश्यति कश्चिदेनम्।",
                "tr": "Some see the spirit as a wonder, others hear of it as a wonder.",
                "src": "Bhagavad Gita 2.29",
                "g": "Marvel at the extraordinary journey happening within you."
            },
            {
                "t": "Everlasting Delight",
                "s": "सुखमात्यन्तिकं यत्तद्बुद्धिग्राह्यमतीन्द्रियम्।",
                "tr": "Realize that supreme joy which lies beyond sensory limits.",
                "src": "Bhagavad Gita 6.21",
                "g": "The love growing in your heart is a permanent gift."
            },
            {
                "t": "Harmonious Heart",
                "s": "समत्वं योग उच्यते।",
                "tr": "Evenness of mind and harmony is called Yoga.",
                "src": "Bhagavad Gita 2.48",
                "g": "Your grateful heart creates a harmonious environment for your child."
            },
            {
                "t": "Sacred Source",
                "s": "अहं सर्वस्य प्रभवो मत्तः सर्वं प्रवर्तते।",
                "tr": "I am the source of all; from Me everything emanates.",
                "src": "Bhagavad Gita 10.8",
                "g": "Acknowledge the miracle of life unfolding through you."
            }
        ]
    },
    "Restless": {
        "label": "🌀 Restless & Impatient",
        "context_prompt": "When waiting feels long or stillness is hard...",
        "default_img": "https://images.unsplash.com/photo-1519817650390-64a93db51149?auto=format&fit=crop&w=800&q=80",
        "default_accent": "rgba(230, 160, 180, 0.4)",
        "quotes": [
            {
                "t": "Patience in Growth",
                "s": "कालेन आत्मनि विन्दति।",
                "tr": "In due course of time, wisdom and fulfillment unfold naturally.",
                "src": "Bhagavad Gita 4.38",
                "g": "Nature never rushes, yet everything is accomplished on time."
            },
            {
                "t": "Steadying the Flame",
                "s": "यथा दीपो निवातस्थो नेङ्गते सोपमा स्मृता।",
                "tr": "Like a lamp in a windless place that does not flicker.",
                "src": "Bhagavad Gita 6.19",
                "g": "Gently bring your wandering focus back to this quiet breath."
            },
            {
                "t": "Mastering Impatience",
                "s": "चञ्चलं हि मनः कृष्ण प्रमाथि बलवद्दृढम्।",
                "tr": "The mind is restless and turbulent, but controlled through practice.",
                "src": "Bhagavad Gita 6.34",
                "g": "It is natural for thoughts to race. Acknowledge them and let them pass."
            },
            {
                "t": "Rooted in Faith",
                "s": "अभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते।",
                "tr": "Through practice and detachment, restlessness is quieted.",
                "src": "Bhagavad Gita 6.35",
                "g": "Practice staying present in today rather than jumping into tomorrow."
            },
            {
                "t": "Unfolding Time",
                "s": "कालोऽस्मि लोकक्षयकृत्प्रवृद्धो।",
                "tr": "Time is the great orchestrator of all creation.",
                "src": "Bhagavad Gita 11.32",
                "g": "Trust time. Every single day of waiting is growing your child."
            },
            {
                "t": "Inner Anchorage",
                "s": "यस्मिन्स्थितो न दुःखेन गुरुणापि विचाल्यते।",
                "tr": "Established within, one is not moved even by heavy trials.",
                "src": "Bhagavad Gita 6.22",
                "g": "Anchor yourself in patience—your body knows the exact timing."
            },
            {
                "t": "Calm Impulse",
                "s": "इहैव तैर्जितः सर्गो येषां साम्ये स्थितं मनः।",
                "tr": "Creation is conquered by those whose minds are established in equality.",
                "src": "Bhagavad Gita 5.19",
                "g": "Replace restless urges with quiet trust in your journey."
            },
            {
                "t": "Peaceful Focus",
                "s": "प्रशान्तमनसं ह्येनं योगिनं सुखमुत्तमम्।",
                "tr": "Supreme happiness comes to one whose mind is peaceful.",
                "src": "Bhagavad Gita 6.27",
                "g": "Quiet the urgency. Everything is maturing as it should."
            },
            {
                "t": "The Sacred Rhythm",
                "s": "नैनं प्राप्य न रिष्यति।",
                "tr": "Nothing of value is lost in steady, patient growth.",
                "src": "Bhagavad Gita 2.40",
                "g": "No effort is wasted. Every quiet moment builds inner capacity."
            },
            {
                "t": "Stillness Within Movement",
                "s": "कर्मण्यकर्म यः पश्येदकर्मणि च कर्म यः।",
                "tr": "One who sees stillness in action and action in stillness is wise.",
                "src": "Bhagavad Gita 4.18",
                "g": "Even in physical waiting, immense creative growth is occurring."
            }
        ]
    },
    "Hopeful": {
        "label": "✨ Hopeful & Inspired",
        "context_prompt": "When looking forward to the miracle of new life...",
        "default_img": "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&w=800&q=80",
        "default_accent": "rgba(255, 200, 120, 0.4)",
        "quotes": [
            {
                "t": "The Dawn of Tomorrow",
                "s": "उत्सर्पिणी जननी विश्वधात्री।",
                "tr": "The mother is the rising dawn and the nurturer of the universe.",
                "src": "Rig Veda 1.113.1",
                "g": "You are preparing to welcome a beautiful new soul into the world."
            },
            {
                "t": "Illuminating Faith",
                "s": "तेजोमयः प्राणः।",
                "tr": "Life energy is inherently luminous and filled with light.",
                "src": "Chandogya Upanishad 6.5.4",
                "g": "Let your hopes illuminate the road ahead with joy and courage."
            },
            {
                "t": "Ever-Renewing Hope",
                "s": "नवो नवो भवति जायमानः।",
                "tr": "With every birth, life renews itself anew.",
                "src": "Rig Veda 10.85.19",
                "g": "You are participating in the eternal renewal of existence."
            },
            {
                "t": "Divine Intent",
                "s": "तदैक्षत बहु स्यां प्रजायेयेति।",
                "tr": "It willed: May I become many, may I grow life.",
                "src": "Chandogya Upanishad 6.2.3",
                "g": "Your desire to love and care is a reflection of cosmic goodwill."
            },
            {
                "t": "Path of Auspiciousness",
                "s": "भद्रं नो अपि वातय मनः।",
                "tr": "May auspiciousness and goodness fill our minds.",
                "src": "Rig Veda 10.20.1",
                "g": "Envision a peaceful, beautiful birth experience for you both."
            },
            {
                "t": "Unfolding Miracle",
                "s": "बीजस्य वन्तरङ्गे प्राणः।",
                "tr": "Within the tiny seed resides the potential of the giant tree.",
                "src": "Svetasvatara Upanishad 5.12",
                "g": "Small beginnings are maturing into a lifetime of love."
            },
            {
                "t": "Pure Purpose",
                "s": "यतो वा इमानि भूतानि जायन्ते।",
                "tr": "From love all beings come into existence.",
                "src": "Taittiriya Upanishad 3.1.1",
                "g": "Love is the foundation of your journey into motherhood."
            },
            {
                "t": "Guiding Light",
                "s": "सूर्य आत्मा जगतस्तस्थुषश्च।",
                "tr": "The sun is the radiant soul of all that moves and rests.",
                "src": "Rig Veda 1.115.1",
                "g": "Let hope be your inner sun on bright days and quiet nights."
            },
            {
                "t": "Endless Blessing",
                "s": "शं नो भवन्तु द्विपदे शं चतुष्पदे।",
                "tr": "May peace and well-being enfold all our surroundings.",
                "src": "Rig Veda 7.35.15",
                "g": "Surrender to the sweet expectation of what is to come."
            },
            {
                "t": "Cosmic Protection",
                "s": "विष्णुर्योनिं कल्पयतु त्वष्टा रूपाणि पिंशतु।",
                "tr": "May the divine power shape the vessel and form the life within.",
                "src": "Rig Veda 10.184.1",
                "g": "Trust that your baby is guided and sheltered at every moment."
            }
        ]
    }
}

def generate_quotes_file():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_dir, "data")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "vedic_quotes.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(SEED_DATA, f, ensure_ascii=False, indent=2)

    total_quotes = sum(len(v["quotes"]) for v in SEED_DATA.values())
    print(f"Successfully generated {output_path}")
    print(f"Total Emotions: {len(SEED_DATA)} | Total Quotes: {total_quotes}")

if __name__ == "__main__":
    generate_quotes_file()