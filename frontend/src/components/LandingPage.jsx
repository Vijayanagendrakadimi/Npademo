import { Ship, Anchor, Package, FileText, MapPin, Phone, Mail, ExternalLink } from 'lucide-react'

export default function LandingPage() {
  const ports = [
    { name: 'Lagos Port Complex', location: 'Lagos State' },
    { name: 'Tincan Island Port', location: 'Lagos State' },
    { name: 'Rivers Port Complex', location: 'Rivers State' },
    { name: 'Onne Port Complex', location: 'Rivers State' },
    { name: 'Delta Port Complex', location: 'Delta State' },
    { name: 'Calabar Port', location: 'Cross River State' },
    { name: 'Lekki Deep Sea Port', location: 'Lagos State' },
  ]

  return (
    <div className="min-h-screen">
      {/* Navigation Header */}
      <nav className="bg-white/95 backdrop-blur-sm shadow-md sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-20">
            <div className="flex items-center gap-3">
              <Anchor className="w-10 h-10 text-emerald-700" />
              <div>
                <h1 className="text-xl font-bold text-gray-900">Nigerian Ports Authority</h1>
                <p className="text-xs text-gray-600">Federal Ministry of Marine & Blue Economy</p>
              </div>
            </div>
            <div className="hidden md:flex items-center gap-6">
              <a href="#services" className="text-gray-700 hover:text-emerald-700 font-medium transition-colors">Services</a>
              <a href="#ports" className="text-gray-700 hover:text-emerald-700 font-medium transition-colors">Ports</a>
              <a href="#permits" className="text-gray-700 hover:text-emerald-700 font-medium transition-colors">Permits</a>
              <a href="#contact" className="text-gray-700 hover:text-emerald-700 font-medium transition-colors">Contact</a>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative py-20 px-4">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-5xl md:text-6xl font-bold text-white mb-6 drop-shadow-lg">
              Welcome To Nigerian Ports Authority
            </h2>
            <p className="text-xl md:text-2xl text-white/95 max-w-3xl mx-auto leading-relaxed drop-shadow-md">
              The Nigerian Ports Authority (NPA) is a Federal Government Agency that governs and operates the Ports in Nigeria.
            </p>
            <div className="mt-8 flex flex-col sm:flex-row gap-4 justify-center">
              <button className="bg-emerald-600 hover:bg-emerald-700 text-white px-8 py-4 rounded-lg font-semibold text-lg shadow-xl transition-all transform hover:scale-105">
                Customer Portal
              </button>
              <button className="bg-white/90 hover:bg-white text-emerald-700 px-8 py-4 rounded-lg font-semibold text-lg shadow-xl transition-all transform hover:scale-105">
                Port Tariffs
              </button>
            </div>
          </div>

          {/* Quick Services */}
          <div id="services" className="grid md:grid-cols-3 gap-6 mb-16">
            <ServiceCard
              icon={<Ship className="w-10 h-10" />}
              title="Port Information"
              description="Access comprehensive information about NPA services, operations, and port facilities"
            />
            <ServiceCard
              icon={<FileText className="w-10 h-10" />}
              title="Permit Applications"
              description="Apply for port permits and licenses through our streamlined process"
            />
            <ServiceCard
              icon={<Package className="w-10 h-10" />}
              title="Cargo Handling"
              description="Learn about import/export procedures and cargo handling guidelines"
            />
          </div>
        </div>
      </section>

      {/* Port Locations */}
      <section id="ports" className="py-16 px-4 bg-white/95 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-4xl font-bold text-gray-900 mb-4 text-center">Port Locations</h2>
          <p className="text-gray-600 text-center mb-12 max-w-2xl mx-auto">
            NPA operates major ports across Nigeria, facilitating international trade and commerce
          </p>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
            {ports.map((port, index) => (
              <PortCard key={index} name={port.name} location={port.location} />
            ))}
          </div>
        </div>
      </section>

      {/* AI Assistant CTA */}
      <section className="py-16 px-4">
        <div className="max-w-4xl mx-auto">
          <div className="bg-gradient-to-r from-emerald-600 to-teal-600 rounded-2xl p-10 shadow-2xl text-center">
            <h2 className="text-3xl font-bold text-white mb-4">
              Need Assistance? Chat With Our AI Assistant
            </h2>
            <p className="text-white/90 text-lg mb-6">
              Get instant answers about port services, permits, and procedures
            </p>
            <div className="flex flex-wrap items-center justify-center gap-6 text-white/90">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                <span>Available 24/7</span>
              </div>
              <span>•</span>
              <span>Instant Responses</span>
              <span>•</span>
              <span>Multi-Language Support</span>
            </div>
            <p className="mt-6 text-white/80 text-sm">
              Click the chat icon in the bottom right corner to start
            </p>
          </div>
        </div>
      </section>

      {/* Contact Information */}
      <section id="contact" className="py-16 px-4 bg-white/95 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-4xl font-bold text-gray-900 mb-12 text-center">Contact Us</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <ContactCard
              icon={<MapPin className="w-8 h-8" />}
              title="Head Office"
              content="26/28 Marina, Lagos, Nigeria"
            />
            <ContactCard
              icon={<Phone className="w-8 h-8" />}
              title="Phone"
              content="+234-1-2715001"
            />
            <ContactCard
              icon={<Mail className="w-8 h-8" />}
              title="Email"
              content="info@nigerianports.gov.ng"
            />
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-8 px-4">
        <div className="max-w-7xl mx-auto text-center">
          <p className="text-gray-400">
            © 2025 Nigerian Ports Authority. All rights reserved.
          </p>
          <p className="text-gray-500 text-sm mt-2">
            Under the supervision of the Federal Ministry of Marine & Blue Economy
          </p>
        </div>
      </footer>
    </div>
  )
}

function ServiceCard({ icon, title, description }) {
  return (
    <div className="bg-white/95 backdrop-blur-sm rounded-xl p-8 shadow-xl hover:shadow-2xl transition-all transform hover:-translate-y-1 border border-emerald-100">
      <div className="text-emerald-600 mb-4">{icon}</div>
      <h3 className="text-xl font-bold text-gray-900 mb-3">{title}</h3>
      <p className="text-gray-600 leading-relaxed">{description}</p>
    </div>
  )
}

function PortCard({ name, location }) {
  return (
    <div className="bg-gradient-to-br from-emerald-50 to-teal-50 rounded-lg p-6 border border-emerald-200 hover:border-emerald-400 transition-all hover:shadow-lg group cursor-pointer">
      <div className="flex items-start justify-between mb-2">
        <Ship className="w-6 h-6 text-emerald-600" />
        <ExternalLink className="w-4 h-4 text-gray-400 group-hover:text-emerald-600 transition-colors" />
      </div>
      <h3 className="font-bold text-gray-900 mb-1">{name}</h3>
      <p className="text-sm text-gray-600 flex items-center gap-1">
        <MapPin className="w-3 h-3" />
        {location}
      </p>
    </div>
  )
}

function ContactCard({ icon, title, content }) {
  return (
    <div className="text-center p-6 bg-gradient-to-br from-emerald-50 to-teal-50 rounded-xl border border-emerald-200">
      <div className="inline-flex items-center justify-center w-16 h-16 bg-emerald-600 text-white rounded-full mb-4">
        {icon}
      </div>
      <h3 className="font-bold text-gray-900 mb-2">{title}</h3>
      <p className="text-gray-600">{content}</p>
    </div>
  )
}
