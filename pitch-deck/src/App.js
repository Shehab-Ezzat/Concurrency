import React, { useState, useEffect } from 'react';

const PitchDeck = () => {
  const [currentSlide, setCurrentSlide] = useState(0);
  const [isFullscreen, setIsFullscreen] = useState(false);

  const slides = [
    {
      id: 1,
      type: 'title',
      title: 'Company Name',
      subtitle: 'Revolutionizing the Future',
      tagline: 'Innovative Solutions for Modern Challenges',
    },
    {
      id: 2,
      type: 'problem',
      title: 'The Problem',
      content: [
        'Market inefficiencies cost businesses $500B annually',
        'Current solutions are outdated and fragmented',
        '73% of users report dissatisfaction with existing tools',
        'Manual processes waste 20+ hours per week',
      ],
    },
    {
      id: 3,
      type: 'solution',
      title: 'Our Solution',
      subtitle: 'A Revolutionary Platform',
      features: [
        { name: 'AI-Powered Automation', desc: 'Reduce manual work by 90%' },
        { name: 'Seamless Integration', desc: 'Works with existing tools' },
        { name: 'Real-time Analytics', desc: 'Data-driven insights' },
        { name: 'Enterprise Security', desc: 'Bank-level encryption' },
      ],
    },
    {
      id: 4,
      type: 'product',
      title: 'Product Demo',
      subtitle: 'See It In Action',
      highlights: [
        'Intuitive dashboard with real-time metrics',
        'One-click automation for repetitive tasks',
        'Collaborative workspace for teams',
        'Mobile-first responsive design',
      ],
    },
    {
      id: 5,
      type: 'market',
      title: 'Market Opportunity',
      tam: '$120B',
      sam: '$45B',
      som: '$8B',
      growth: '28% CAGR',
    },
    {
      id: 6,
      type: 'business-model',
      title: 'Business Model',
      tiers: [
        { name: 'Starter', price: '$29', features: ['Up to 10 users', 'Basic features', 'Email support'] },
        { name: 'Professional', price: '$99', features: ['Up to 50 users', 'Advanced features', 'Priority support'], highlight: true },
        { name: 'Enterprise', price: 'Custom', features: ['Unlimited users', 'All features', 'Dedicated support'] },
      ],
    },
    {
      id: 7,
      type: 'traction',
      title: 'Traction & Metrics',
      metrics: [
        { label: 'Active Users', value: '50K+', growth: '+180%' },
        { label: 'Monthly Revenue', value: '$2.5M', growth: '+240%' },
        { label: 'Customer Retention', value: '94%', growth: '+12%' },
        { label: 'NPS Score', value: '72', growth: '+8pts' },
      ],
    },
    {
      id: 8,
      type: 'competition',
      title: 'Competitive Advantage',
      competitors: [
        { name: 'Us', price: '$$', ai: true, integration: true, ux: true, support: true },
        { name: 'Competitor A', price: '$$$', ai: false, integration: true, ux: false, support: true },
        { name: 'Competitor B', price: '$', ai: false, integration: false, ux: true, support: false },
        { name: 'Competitor C', price: '$$$$', ai: true, integration: false, ux: false, support: true },
      ],
    },
    {
      id: 9,
      type: 'team',
      title: 'Our Team',
      members: [
        { name: 'Jane Smith', role: 'CEO & Co-Founder', background: 'Ex-Google, Stanford MBA' },
        { name: 'John Doe', role: 'CTO & Co-Founder', background: 'Ex-Amazon, MIT CS' },
        { name: 'Sarah Johnson', role: 'VP Product', background: 'Ex-Microsoft, 15+ years' },
        { name: 'Mike Chen', role: 'VP Engineering', background: 'Ex-Meta, Berkeley PhD' },
      ],
    },
    {
      id: 10,
      type: 'roadmap',
      title: 'Product Roadmap',
      quarters: [
        { q: 'Q1 2025', items: ['Mobile app launch', 'API v2.0', 'Advanced analytics'] },
        { q: 'Q2 2025', items: ['Enterprise features', 'White-label solution', 'International expansion'] },
        { q: 'Q3 2025', items: ['AI assistant', 'Marketplace launch', 'Strategic partnerships'] },
        { q: 'Q4 2025', items: ['IPO preparation', 'Global scaling', 'M&A opportunities'] },
      ],
    },
    {
      id: 11,
      type: 'financials',
      title: 'Financial Projections',
      years: [
        { year: '2024', revenue: '$8M', users: '50K', margin: '15%' },
        { year: '2025', revenue: '$28M', users: '180K', margin: '25%' },
        { year: '2026', revenue: '$75M', users: '500K', margin: '35%' },
        { year: '2027', revenue: '$180M', users: '1.2M', margin: '42%' },
      ],
    },
    {
      id: 12,
      type: 'funding',
      title: 'Funding Ask',
      amount: '$15M',
      series: 'Series A',
      use: [
        { category: 'Product Development', percent: 40 },
        { category: 'Sales & Marketing', percent: 35 },
        { category: 'Operations', percent: 15 },
        { category: 'Hiring', percent: 10 },
      ],
    },
    {
      id: 13,
      type: 'testimonials',
      title: 'What Customers Say',
      quotes: [
        { text: 'This platform transformed our workflow. We saved 30 hours per week!', author: 'Sarah K., VP Operations at TechCorp' },
        { text: 'The ROI was immediate. Best investment we made this year.', author: 'Michael R., CEO at StartupXYZ' },
        { text: 'Intuitive, powerful, and reliable. Our team loves it.', author: 'Emily T., Product Manager at InnovateCo' },
      ],
    },
    {
      id: 14,
      type: 'closing',
      title: 'Let\'s Build the Future Together',
      cta: 'Join Us on This Journey',
      contact: 'hello@company.com',
    },
  ];

  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.key === 'ArrowRight' || e.key === ' ') {
        e.preventDefault();
        setCurrentSlide((prev) => (prev + 1) % slides.length);
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        setCurrentSlide((prev) => (prev - 1 + slides.length) % slides.length);
      } else if (e.key === 'f' || e.key === 'F') {
        toggleFullscreen();
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [slides.length]);

  const nextSlide = () => {
    setCurrentSlide((prev) => (prev + 1) % slides.length);
  };

  const prevSlide = () => {
    setCurrentSlide((prev) => (prev - 1 + slides.length) % slides.length);
  };

  const toggleFullscreen = () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen();
      setIsFullscreen(true);
    } else {
      document.exitFullscreen();
      setIsFullscreen(false);
    }
  };

  const renderSlide = (slide) => {
    switch (slide.type) {
      case 'title':
        return <TitleSlide {...slide} />;
      case 'problem':
        return <ProblemSlide {...slide} />;
      case 'solution':
        return <SolutionSlide {...slide} />;
      case 'product':
        return <ProductSlide {...slide} />;
      case 'market':
        return <MarketSlide {...slide} />;
      case 'business-model':
        return <BusinessModelSlide {...slide} />;
      case 'traction':
        return <TractionSlide {...slide} />;
      case 'competition':
        return <CompetitionSlide {...slide} />;
      case 'team':
        return <TeamSlide {...slide} />;
      case 'roadmap':
        return <RoadmapSlide {...slide} />;
      case 'financials':
        return <FinancialsSlide {...slide} />;
      case 'funding':
        return <FundingSlide {...slide} />;
      case 'testimonials':
        return <TestimonialsSlide {...slide} />;
      case 'closing':
        return <ClosingSlide {...slide} />;
      default:
        return null;
    }
  };

  return (
    <div className="relative w-screen h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 overflow-hidden">
      <div className="absolute inset-0 bg-[url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNjAiIGhlaWdodD0iNjAiIHZpZXdCb3g9IjAgMCA2MCA2MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZyBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPjxnIGZpbGw9IiNmZmZmZmYiIGZpbGwtb3BhY2l0eT0iMC4wMyI+PHBhdGggZD0iTTM2IDM0djItaDJ2LTJoLTJ6bTAgNGgtMnYyaDJ2LTJ6bTAtOGgydi0yaC0ydjJ6bS0yLTJoLTJ2Mmgydi0yem0yLTJoMnYtMmgtMnYyem0tMiAwdi0yaC0ydjJoMnptMiAydjJoMnYtMmgtMnptLTIgMGgtMnYyaDJ2LTJ6Ii8+PC9nPjwvZz48L3N2Zz4=')] opacity-40"></div>
      
      <div className="relative h-full flex items-center justify-center p-8">
        <div className="w-full max-w-6xl h-full flex flex-col">
          <div className="flex-1 bg-white rounded-2xl shadow-2xl overflow-hidden animate-fade-in">
            {renderSlide(slides[currentSlide])}
          </div>

          <div className="flex items-center justify-between mt-6 text-white">
            <button
              onClick={prevSlide}
              disabled={currentSlide === 0}
              className="px-6 py-3 bg-white/10 hover:bg-white/20 rounded-lg backdrop-blur-sm transition-all disabled:opacity-30 disabled:cursor-not-allowed font-medium"
            >
              ← Previous
            </button>

            <div className="flex items-center gap-4">
              <span className="text-sm font-medium bg-white/10 px-4 py-2 rounded-lg backdrop-blur-sm">
                {currentSlide + 1} / {slides.length}
              </span>
              <button
                onClick={toggleFullscreen}
                className="px-4 py-2 bg-white/10 hover:bg-white/20 rounded-lg backdrop-blur-sm transition-all text-sm font-medium"
              >
                {isFullscreen ? 'Exit Fullscreen' : 'Fullscreen (F)'}
              </button>
            </div>

            <button
              onClick={nextSlide}
              disabled={currentSlide === slides.length - 1}
              className="px-6 py-3 bg-white/10 hover:bg-white/20 rounded-lg backdrop-blur-sm transition-all disabled:opacity-30 disabled:cursor-not-allowed font-medium"
            >
              Next →
            </button>
          </div>

          <div className="flex gap-1 mt-4 justify-center">
            {slides.map((_, index) => (
              <button
                key={index}
                onClick={() => setCurrentSlide(index)}
                className={`h-1.5 rounded-full transition-all ${
                  index === currentSlide ? 'w-8 bg-white' : 'w-1.5 bg-white/30'
                }`}
              />
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

const TitleSlide = ({ title, subtitle, tagline }) => (
  <div className="h-full flex flex-col items-center justify-center bg-gradient-to-br from-indigo-600 via-purple-600 to-pink-600 text-white p-16">
    <div className="text-center space-y-8 animate-slide-up">
      <h1 className="text-7xl font-black tracking-tight">{title}</h1>
      <h2 className="text-4xl font-bold opacity-90">{subtitle}</h2>
      <p className="text-2xl font-light opacity-80 max-w-2xl">{tagline}</p>
      <div className="pt-8">
        <div className="inline-block px-8 py-3 bg-white/20 backdrop-blur-sm rounded-full text-lg font-medium">
          Investor Pitch Deck 2025
        </div>
      </div>
    </div>
  </div>
);

const ProblemSlide = ({ title, content }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-slate-50 to-slate-100">
    <h2 className="text-5xl font-black text-slate-900 mb-12">{title}</h2>
    <div className="flex-1 flex flex-col justify-center space-y-6">
      {content.map((item, index) => (
        <div
          key={index}
          className="flex items-start gap-6 p-6 bg-white rounded-xl shadow-md hover:shadow-lg transition-shadow"
          style={{ animationDelay: `${index * 0.1}s` }}
        >
          <div className="flex-shrink-0 w-12 h-12 bg-red-500 rounded-full flex items-center justify-center text-white font-bold text-xl">
            {index + 1}
          </div>
          <p className="text-xl text-slate-700 font-medium pt-2">{item}</p>
        </div>
      ))}
    </div>
  </div>
);

const SolutionSlide = ({ title, subtitle, features }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-emerald-50 to-teal-50">
    <h2 className="text-5xl font-black text-slate-900 mb-4">{title}</h2>
    <p className="text-2xl text-slate-600 mb-12">{subtitle}</p>
    <div className="grid grid-cols-2 gap-6 flex-1">
      {features.map((feature, index) => (
        <div
          key={index}
          className="bg-white rounded-2xl p-8 shadow-lg hover:shadow-xl transition-all hover:-translate-y-1"
        >
          <div className="w-16 h-16 bg-gradient-to-br from-emerald-500 to-teal-500 rounded-xl mb-6 flex items-center justify-center">
            <div className="w-8 h-8 bg-white rounded-lg"></div>
          </div>
          <h3 className="text-2xl font-bold text-slate-900 mb-3">{feature.name}</h3>
          <p className="text-lg text-slate-600">{feature.desc}</p>
        </div>
      ))}
    </div>
  </div>
);

const ProductSlide = ({ title, subtitle, highlights }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-blue-50 to-indigo-50">
    <h2 className="text-5xl font-black text-slate-900 mb-4">{title}</h2>
    <p className="text-2xl text-slate-600 mb-12">{subtitle}</p>
    <div className="flex-1 flex items-center justify-center">
      <div className="w-full max-w-4xl">
        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-2xl shadow-2xl p-8 mb-8">
          <div className="flex gap-2 mb-6">
            <div className="w-3 h-3 rounded-full bg-red-500"></div>
            <div className="w-3 h-3 rounded-full bg-yellow-500"></div>
            <div className="w-3 h-3 rounded-full bg-green-500"></div>
          </div>
          <div className="space-y-4">
            {[1, 2, 3].map((i) => (
              <div key={i} className="h-4 bg-slate-700 rounded" style={{ width: `${100 - i * 15}%` }}></div>
            ))}
          </div>
        </div>
        <div className="grid grid-cols-2 gap-4">
          {highlights.map((highlight, index) => (
            <div key={index} className="flex items-center gap-3 text-slate-700">
              <div className="w-2 h-2 bg-indigo-600 rounded-full"></div>
              <span className="text-lg">{highlight}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  </div>
);

const MarketSlide = ({ title, tam, sam, som, growth }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-violet-50 to-purple-50">
    <h2 className="text-5xl font-black text-slate-900 mb-16">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="grid grid-cols-3 gap-8 w-full max-w-5xl">
        <div className="text-center">
          <div className="w-64 h-64 mx-auto bg-gradient-to-br from-purple-200 to-purple-300 rounded-full flex items-center justify-center mb-6 shadow-xl">
            <div className="text-center">
              <div className="text-6xl font-black text-purple-900">{tam}</div>
              <div className="text-xl font-bold text-purple-700 mt-2">TAM</div>
            </div>
          </div>
          <p className="text-lg text-slate-600 font-medium">Total Addressable Market</p>
        </div>
        <div className="text-center">
          <div className="w-56 h-56 mx-auto bg-gradient-to-br from-purple-300 to-purple-400 rounded-full flex items-center justify-center mb-6 shadow-xl mt-4">
            <div className="text-center">
              <div className="text-5xl font-black text-purple-900">{sam}</div>
              <div className="text-lg font-bold text-purple-700 mt-2">SAM</div>
            </div>
          </div>
          <p className="text-lg text-slate-600 font-medium">Serviceable Available Market</p>
        </div>
        <div className="text-center">
          <div className="w-48 h-48 mx-auto bg-gradient-to-br from-purple-400 to-purple-500 rounded-full flex items-center justify-center mb-6 shadow-xl mt-8">
            <div className="text-center">
              <div className="text-4xl font-black text-white">{som}</div>
              <div className="text-base font-bold text-purple-100 mt-2">SOM</div>
            </div>
          </div>
          <p className="text-lg text-slate-600 font-medium">Serviceable Obtainable Market</p>
        </div>
      </div>
    </div>
    <div className="text-center">
      <div className="inline-block px-8 py-4 bg-purple-600 text-white rounded-xl text-2xl font-bold shadow-lg">
        Growing at {growth}
      </div>
    </div>
  </div>
);

const BusinessModelSlide = ({ title, tiers }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-amber-50 to-orange-50">
    <h2 className="text-5xl font-black text-slate-900 mb-16">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="grid grid-cols-3 gap-8 w-full max-w-6xl">
        {tiers.map((tier, index) => (
          <div
            key={index}
            className={`bg-white rounded-2xl p-8 shadow-lg ${
              tier.highlight ? 'ring-4 ring-orange-500 scale-105 shadow-2xl' : ''
            } transition-all hover:-translate-y-2`}
          >
            {tier.highlight && (
              <div className="bg-orange-500 text-white text-sm font-bold px-4 py-1 rounded-full inline-block mb-4">
                MOST POPULAR
              </div>
            )}
            <h3 className="text-2xl font-bold text-slate-900 mb-2">{tier.name}</h3>
            <div className="mb-6">
              <span className="text-5xl font-black text-slate-900">{tier.price}</span>
              {tier.price !== 'Custom' && <span className="text-slate-600">/month</span>}
            </div>
            <ul className="space-y-3">
              {tier.features.map((feature, i) => (
                <li key={i} className="flex items-start gap-3">
                  <div className="w-5 h-5 bg-green-500 rounded-full flex-shrink-0 mt-0.5"></div>
                  <span className="text-slate-700">{feature}</span>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  </div>
);

const TractionSlide = ({ title, metrics }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-green-50 to-emerald-50">
    <h2 className="text-5xl font-black text-slate-900 mb-16">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="grid grid-cols-2 gap-8 w-full max-w-5xl">
        {metrics.map((metric, index) => (
          <div
            key={index}
            className="bg-white rounded-2xl p-10 shadow-lg hover:shadow-xl transition-all"
          >
            <div className="text-6xl font-black text-slate-900 mb-2">{metric.value}</div>
            <div className="text-xl font-semibold text-slate-600 mb-4">{metric.label}</div>
            <div className="inline-block px-4 py-2 bg-green-100 text-green-700 rounded-lg font-bold">
              {metric.growth}
            </div>
          </div>
        ))}
      </div>
    </div>
  </div>
);

const CompetitionSlide = ({ title, competitors }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-cyan-50 to-blue-50">
    <h2 className="text-5xl font-black text-slate-900 mb-12">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="w-full max-w-5xl">
        <div className="bg-white rounded-2xl shadow-lg overflow-hidden">
          <table className="w-full">
            <thead>
              <tr className="bg-slate-800 text-white">
                <th className="px-6 py-4 text-left text-lg font-bold">Company</th>
                <th className="px-6 py-4 text-center text-lg font-bold">Pricing</th>
                <th className="px-6 py-4 text-center text-lg font-bold">AI-Powered</th>
                <th className="px-6 py-4 text-center text-lg font-bold">Integration</th>
                <th className="px-6 py-4 text-center text-lg font-bold">UX</th>
                <th className="px-6 py-4 text-center text-lg font-bold">Support</th>
              </tr>
            </thead>
            <tbody>
              {competitors.map((comp, index) => (
                <tr
                  key={index}
                  className={`border-b ${index === 0 ? 'bg-blue-50 font-semibold' : ''}`}
                >
                  <td className="px-6 py-4 text-lg">{comp.name}</td>
                  <td className="px-6 py-4 text-center">{comp.price}</td>
                  <td className="px-6 py-4 text-center">
                    {comp.ai ? (
                      <div className="w-6 h-6 bg-green-500 rounded-full mx-auto"></div>
                    ) : (
                      <div className="w-6 h-6 bg-red-500 rounded-full mx-auto"></div>
                    )}
                  </td>
                  <td className="px-6 py-4 text-center">
                    {comp.integration ? (
                      <div className="w-6 h-6 bg-green-500 rounded-full mx-auto"></div>
                    ) : (
                      <div className="w-6 h-6 bg-red-500 rounded-full mx-auto"></div>
                    )}
                  </td>
                  <td className="px-6 py-4 text-center">
                    {comp.ux ? (
                      <div className="w-6 h-6 bg-green-500 rounded-full mx-auto"></div>
                    ) : (
                      <div className="w-6 h-6 bg-red-500 rounded-full mx-auto"></div>
                    )}
                  </td>
                  <td className="px-6 py-4 text-center">
                    {comp.support ? (
                      <div className="w-6 h-6 bg-green-500 rounded-full mx-auto"></div>
                    ) : (
                      <div className="w-6 h-6 bg-red-500 rounded-full mx-auto"></div>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
);

const TeamSlide = ({ title, members }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-rose-50 to-pink-50">
    <h2 className="text-5xl font-black text-slate-900 mb-16">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="grid grid-cols-2 gap-8 w-full max-w-5xl">
        {members.map((member, index) => (
          <div
            key={index}
            className="bg-white rounded-2xl p-8 shadow-lg hover:shadow-xl transition-all flex items-center gap-6"
          >
            <div className="w-24 h-24 bg-gradient-to-br from-pink-400 to-rose-500 rounded-full flex-shrink-0"></div>
            <div>
              <h3 className="text-2xl font-bold text-slate-900 mb-1">{member.name}</h3>
              <p className="text-lg text-pink-600 font-semibold mb-2">{member.role}</p>
              <p className="text-slate-600">{member.background}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  </div>
);

const RoadmapSlide = ({ title, quarters }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-indigo-50 to-blue-50">
    <h2 className="text-5xl font-black text-slate-900 mb-16">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="grid grid-cols-4 gap-6 w-full max-w-6xl">
        {quarters.map((quarter, index) => (
          <div key={index} className="relative">
            <div className="bg-white rounded-2xl p-6 shadow-lg hover:shadow-xl transition-all">
              <div className="text-center mb-6">
                <div className="inline-block px-4 py-2 bg-indigo-600 text-white rounded-lg font-bold text-lg">
                  {quarter.q}
                </div>
              </div>
              <ul className="space-y-3">
                {quarter.items.map((item, i) => (
                  <li key={i} className="flex items-start gap-2">
                    <div className="w-2 h-2 bg-indigo-600 rounded-full mt-2 flex-shrink-0"></div>
                    <span className="text-slate-700 text-sm">{item}</span>
                  </li>
                ))}
              </ul>
            </div>
            {index < quarters.length - 1 && (
              <div className="absolute top-1/2 -right-3 w-6 h-0.5 bg-indigo-300"></div>
            )}
          </div>
        ))}
      </div>
    </div>
  </div>
);

const FinancialsSlide = ({ title, years }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-teal-50 to-cyan-50">
    <h2 className="text-5xl font-black text-slate-900 mb-16">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="w-full max-w-5xl">
        <div className="grid grid-cols-4 gap-6 mb-12">
          {years.map((year, index) => (
            <div
              key={index}
              className="bg-white rounded-2xl p-8 shadow-lg hover:shadow-xl transition-all text-center"
            >
              <div className="text-3xl font-black text-teal-600 mb-6">{year.year}</div>
              <div className="space-y-4">
                <div>
                  <div className="text-sm text-slate-600 mb-1">Revenue</div>
                  <div className="text-2xl font-bold text-slate-900">{year.revenue}</div>
                </div>
                <div>
                  <div className="text-sm text-slate-600 mb-1">Users</div>
                  <div className="text-xl font-bold text-slate-900">{year.users}</div>
                </div>
                <div>
                  <div className="text-sm text-slate-600 mb-1">Margin</div>
                  <div className="text-xl font-bold text-green-600">{year.margin}</div>
                </div>
              </div>
            </div>
          ))}
        </div>
        <div className="bg-white rounded-2xl p-8 shadow-lg">
          <div className="flex items-end justify-between h-48 gap-4">
            {years.map((year, index) => (
              <div key={index} className="flex-1 flex flex-col items-center">
                <div
                  className="w-full bg-gradient-to-t from-teal-500 to-cyan-500 rounded-t-lg transition-all hover:opacity-80"
                  style={{ height: `${(index + 1) * 25}%` }}
                ></div>
                <div className="text-sm font-bold text-slate-700 mt-3">{year.year}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  </div>
);

const FundingSlide = ({ title, amount, series, use }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-yellow-50 to-amber-50">
    <h2 className="text-5xl font-black text-slate-900 mb-8">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="grid grid-cols-2 gap-12 w-full max-w-5xl">
        <div className="flex flex-col justify-center">
          <div className="bg-white rounded-2xl p-12 shadow-xl text-center">
            <div className="text-7xl font-black text-amber-600 mb-4">{amount}</div>
            <div className="text-3xl font-bold text-slate-700">{series}</div>
          </div>
        </div>
        <div className="space-y-4">
          <h3 className="text-2xl font-bold text-slate-900 mb-6">Use of Funds</h3>
          {use.map((item, index) => (
            <div key={index} className="bg-white rounded-xl p-6 shadow-lg">
              <div className="flex items-center justify-between mb-3">
                <span className="text-lg font-semibold text-slate-900">{item.category}</span>
                <span className="text-2xl font-bold text-amber-600">{item.percent}%</span>
              </div>
              <div className="w-full bg-slate-200 rounded-full h-3 overflow-hidden">
                <div
                  className="h-full bg-gradient-to-r from-amber-500 to-yellow-500 rounded-full transition-all"
                  style={{ width: `${item.percent}%` }}
                ></div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  </div>
);

const TestimonialsSlide = ({ title, quotes }) => (
  <div className="h-full flex flex-col p-16 bg-gradient-to-br from-purple-50 to-indigo-50">
    <h2 className="text-5xl font-black text-slate-900 mb-16">{title}</h2>
    <div className="flex-1 flex items-center justify-center">
      <div className="space-y-8 w-full max-w-5xl">
        {quotes.map((quote, index) => (
          <div
            key={index}
            className="bg-white rounded-2xl p-10 shadow-lg hover:shadow-xl transition-all"
          >
            <div className="text-6xl text-purple-300 font-serif mb-4">"</div>
            <p className="text-2xl text-slate-700 italic mb-6 leading-relaxed">{quote.text}</p>
            <p className="text-lg font-semibold text-purple-600">— {quote.author}</p>
          </div>
        ))}
      </div>
    </div>
  </div>
);

const ClosingSlide = ({ title, cta, contact }) => (
  <div className="h-full flex flex-col items-center justify-center bg-gradient-to-br from-slate-900 via-indigo-900 to-purple-900 text-white p-16">
    <div className="text-center space-y-12 animate-slide-up">
      <h1 className="text-6xl font-black tracking-tight">{title}</h1>
      <p className="text-3xl font-bold opacity-90">{cta}</p>
      <div className="pt-8 space-y-6">
        <div className="text-2xl font-light opacity-80">{contact}</div>
        <div className="flex gap-6 justify-center">
          <button className="px-10 py-4 bg-white text-indigo-900 rounded-xl text-xl font-bold hover:bg-opacity-90 transition-all shadow-xl hover:scale-105">
            Schedule a Meeting
          </button>
          <button className="px-10 py-4 bg-white/10 backdrop-blur-sm rounded-xl text-xl font-bold hover:bg-white/20 transition-all">
            Download Deck
          </button>
        </div>
      </div>
    </div>
  </div>
);

export default PitchDeck;
