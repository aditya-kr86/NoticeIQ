import { useState } from 'react'
import './App.css'

function App() {
  const [email, setEmail] = useState('')
  const [submitted, setSubmitted] = useState(false)

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (email) {
      setSubmitted(true)
      setEmail('')
    }
  }

  return (
    <div className="landing-page">
      {/* Navigation */}
      <nav className="navbar">
        <div className="nav-container">
          <div className="logo">
            <span className="logo-icon">📋</span>
            <span className="logo-text">NoticeIQ</span>
          </div>
          <div className="nav-links">
            <a href="#features">Features</a>
            <a href="#how-it-works">How it Works</a>
            <a href="#waitlist" className="btn-nav">Join Waitlist</a>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="hero">
        <div className="hero-content">
          <div className="badge">🚀 Coming Soon</div>
          <h1>
            <span className="gradient-text">WhatsApp-Driven</span>
            <br />Academic Notice Intelligence
          </h1>
          <p className="hero-subtitle">
            Forward the notice. <strong>NoticeIQ does the rest.</strong>
            <br />
            Turn unorganized academic notices into searchable, structured, and publish-ready content.
          </p>
          <div className="hero-cta">
            <a href="#waitlist" className="btn-primary">Get Early Access</a>
            <a href="#how-it-works" className="btn-secondary">See How it Works</a>
          </div>
          <div className="hero-stats">
            <div className="stat">
              <span className="stat-icon">📄</span>
              <span className="stat-text">PDF & Images</span>
            </div>
            <div className="stat">
              <span className="stat-icon">🌐</span>
              <span className="stat-text">Hindi + English</span>
            </div>
            <div className="stat">
              <span className="stat-icon">🤖</span>
              <span className="stat-text">AI-Powered</span>
            </div>
          </div>
        </div>
        <div className="hero-visual">
          <div className="phone-mockup">
            <div className="phone-screen">
              <div className="whatsapp-header">
                <span>💬</span> WhatsApp
              </div>
              <div className="message incoming">
                <div className="message-file">📎 exam_schedule.pdf</div>
                <span className="message-time">10:42 AM</span>
              </div>
              <div className="message outgoing">
                <div className="message-text">✅ Notice processed!</div>
                <div className="message-meta">
                  📋 Title: Final Exam Schedule<br />
                  📅 Date: March 15, 2026<br />
                  🎓 Course: B.Tech
                </div>
                <span className="message-time">10:42 AM</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Problem Section */}
      <section className="problem-section">
        <div className="container">
          <h2>The Problem We're Solving</h2>
          <p className="section-subtitle">
            Academic authorities receive dozens of notices daily via WhatsApp/email
          </p>
          <div className="problem-grid">
            <div className="problem-card">
              <span className="problem-icon">📚</span>
              <h3>Exam Schedules</h3>
              <p>Lost in endless chat threads</p>
            </div>
            <div className="problem-card">
              <span className="problem-icon">📝</span>
              <h3>Form Deadlines</h3>
              <p>Missed due to poor organization</p>
            </div>
            <div className="problem-card">
              <span className="problem-icon">📅</span>
              <h3>Session Calendars</h3>
              <p>Scattered across multiple groups</p>
            </div>
            <div className="problem-card">
              <span className="problem-icon">🏖️</span>
              <h3>Holiday Lists</h3>
              <p>Hard to find when needed</p>
            </div>
          </div>
          <div className="pain-point">
            <span className="pain-icon">😫</span>
            <p>Finding an old notice is painful and time-consuming</p>
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section id="how-it-works" className="how-section">
        <div className="container">
          <h2>How NoticeIQ Works</h2>
          <p className="section-subtitle">
            No logins. No uploads. No admin work. Just forward to WhatsApp.
          </p>
          <div className="steps-grid">
            <div className="step-card">
              <div className="step-number">1</div>
              <div className="step-icon">📱</div>
              <h3>Forward Notice</h3>
              <p>Simply forward any PDF or image to our WhatsApp number</p>
            </div>
            <div className="step-arrow">→</div>
            <div className="step-card">
              <div className="step-number">2</div>
              <div className="step-icon">🔍</div>
              <h3>AI Processing</h3>
              <p>Our AI extracts text from scanned documents in any language</p>
            </div>
            <div className="step-arrow">→</div>
            <div className="step-card">
              <div className="step-number">3</div>
              <div className="step-icon">✨</div>
              <h3>Smart Cleanup</h3>
              <p>Gemini AI cleans OCR noise and extracts structured metadata</p>
            </div>
            <div className="step-arrow">→</div>
            <div className="step-card">
              <div className="step-number">4</div>
              <div className="step-icon">🗄️</div>
              <h3>Organized Storage</h3>
              <p>Original document, clean text, and metadata — all searchable</p>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="features-section">
        <div className="container">
          <h2>Powerful Features</h2>
          <p className="section-subtitle">Everything you need to manage academic notices efficiently</p>
          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">💬</div>
              <h3>WhatsApp Interface</h3>
              <p>Use WhatsApp as your upload interface. No app installations, no learning curve.</p>
            </div>
            <div className="feature-card highlight">
              <div className="feature-icon">🤖</div>
              <h3>AI-Powered OCR</h3>
              <p>Gemini Vision handles scanned documents, even handwritten text in Hindi & English.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">📄</div>
              <h3>Multi-Format Support</h3>
              <p>Works seamlessly with PDF, JPG, and PNG files of any quality.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🌐</div>
              <h3>Multilingual</h3>
              <p>Full support for Hindi, English, and mixed-language notices.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🧹</div>
              <h3>Smart Text Cleaning</h3>
              <p>AI removes OCR artifacts and restores proper formatting automatically.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">📊</div>
              <h3>Auto Metadata</h3>
              <p>Extracts title, dates, course, notice type, and summary automatically.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🔒</div>
              <h3>Original Preserved</h3>
              <p>Original documents are safely archived as legal proof.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">⚡</div>
              <h3>Background Processing</h3>
              <p>Async processing ensures no delays in your WhatsApp experience.</p>
            </div>
          </div>
        </div>
      </section>

      {/* Architecture Preview */}
      <section className="architecture-section">
        <div className="container">
          <h2>Intelligent Architecture</h2>
          <p className="section-subtitle">Every notice becomes three powerful assets</p>
          <div className="architecture-visual">
            <div className="asset-box">
              <div className="asset-icon">📁</div>
              <div className="asset-name">original.pdf</div>
              <div className="asset-desc">Legal proof</div>
            </div>
            <div className="asset-plus">+</div>
            <div className="asset-box">
              <div className="asset-icon">📝</div>
              <div className="asset-name">clean_text.txt</div>
              <div className="asset-desc">Readable content</div>
            </div>
            <div className="asset-plus">+</div>
            <div className="asset-box">
              <div className="asset-icon">🧠</div>
              <div className="asset-name">metadata.json</div>
              <div className="asset-desc">Machine intelligence</div>
            </div>
          </div>
        </div>
      </section>

      {/* Pricing Teaser */}
      <section className="pricing-section">
        <div className="container">
          <h2>Simple Pricing</h2>
          <p className="section-subtitle">Flexible plans for institutions of all sizes</p>
          <div className="pricing-grid">
            <div className="pricing-card">
              <div className="pricing-badge">Starter</div>
              <div className="pricing-price">Free</div>
              <div className="pricing-period">Forever</div>
              <ul className="pricing-features">
                <li>✓ 50 notices/month</li>
                <li>✓ Basic OCR</li>
                <li>✓ WhatsApp integration</li>
                <li>✓ 30-day storage</li>
              </ul>
              <div className="pricing-cta">Coming Soon</div>
            </div>
            <div className="pricing-card featured">
              <div className="pricing-badge">Pro</div>
              <div className="pricing-price">₹999</div>
              <div className="pricing-period">per month</div>
              <ul className="pricing-features">
                <li>✓ Unlimited notices</li>
                <li>✓ Advanced AI OCR</li>
                <li>✓ Priority processing</li>
                <li>✓ 1-year storage</li>
                <li>✓ Search & filters</li>
                <li>✓ Export options</li>
              </ul>
              <div className="pricing-cta">Coming Soon</div>
            </div>
            <div className="pricing-card">
              <div className="pricing-badge">Enterprise</div>
              <div className="pricing-price">Custom</div>
              <div className="pricing-period">contact us</div>
              <ul className="pricing-features">
                <li>✓ Everything in Pro</li>
                <li>✓ Unlimited storage</li>
                <li>✓ API access</li>
                <li>✓ White-label option</li>
                <li>✓ Dedicated support</li>
              </ul>
              <div className="pricing-cta">Coming Soon</div>
            </div>
          </div>
        </div>
      </section>

      {/* Waitlist Section */}
      <section id="waitlist" className="waitlist-section">
        <div className="container">
          <div className="waitlist-content">
            <span className="waitlist-badge">🎉 Early Access</span>
            <h2>Be the First to Experience NoticeIQ</h2>
            <p>Join our waitlist and get exclusive early access when we launch.</p>
            {submitted ? (
              <div className="success-message">
                <span className="success-icon">✅</span>
                <p>Thank you! You're on the waitlist. We'll notify you when we launch!</p>
              </div>
            ) : (
              <form onSubmit={handleSubmit} className="waitlist-form">
                <input
                  type="email"
                  placeholder="Enter your email address"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                />
                <button type="submit" className="btn-primary">
                  Join Waitlist
                </button>
              </form>
            )}
            <p className="waitlist-note">🔒 No spam, ever. Unsubscribe anytime.</p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="footer">
        <div className="container">
          <div className="footer-content">
            <div className="footer-brand">
              <div className="logo">
                <span className="logo-icon">📋</span>
                <span className="logo-text">NoticeIQ</span>
              </div>
              <p>WhatsApp-Driven Academic Notice Intelligence</p>
            </div>
            <div className="footer-links">
              <div className="footer-col">
                <h4>Product</h4>
                <a href="#features">Features</a>
                <a href="#how-it-works">How it Works</a>
                <a href="#waitlist">Pricing</a>
              </div>
              <div className="footer-col">
                <h4>Company</h4>
                <a href="#about">About</a>
                <a href="#contact">Contact</a>
                <a href="#blog">Blog</a>
              </div>
              <div className="footer-col">
                <h4>Legal</h4>
                <a href="#privacy">Privacy Policy</a>
                <a href="#terms">Terms of Service</a>
              </div>
            </div>
          </div>
          <div className="footer-bottom">
            <p>&copy; 2026 NoticeIQ. All rights reserved.</p>
            <p>Made with ❤️ for Indian Academia</p>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default App
