# EasyClaw Industry Selector - Preview Card Component
# Copy this structure for the landing page

## Industry Preview Cards Grid (Landing Page)

### HTML Structure:

```html
<!-- Industry Grid Section -->
<section id="industries-preview" class="py-20 bg-gray-800">
  <div class="max-w-7xl mx-auto px-4">
    
    <!-- Section Header -->
    <div class="text-center mb-12">
      <h2 class="text-4xl font-bold mb-4">
        Choose Your Industry
      </h2>
      <p class="text-gray-400 text-lg max-w-2xl mx-auto">
        Select your primary industry for RM50. Each Claw is trained specifically 
        for your field. Add more industries later for just RM20 each.
      </p>
    </div>
    
    <!-- Industry Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      
      <!-- Card Template (Repeat for each industry) -->
      
      <!-- YouTuber -->
      <div class="industry-card bg-gray-700 rounded-xl p-6 hover:shadow-2xl transition-all cursor-pointer group"
           onclick="showIndustryPreview('youtuber')">
        <div class="text-4xl mb-4 group-hover:scale-110 transition-transform">🎬</div>
        <h3 class="text-xl font-bold mb-2">YouTuber</h3>
        <p class="text-gray-400 text-sm mb-4">
          Content creation on autopilot
        </p>
        
        <ul class="text-sm text-gray-300 space-y-1 mb-4">
          <li>• Auto-script writing</li>
          <li>• Voice generation</li>
          <li>• Auto-editing</li>
        </ul>
        
        <div class="flex gap-2">
          <button class="flex-1 bg-gray-600 hover:bg-gray-500 py-2 rounded-lg text-sm transition"
                  onclick="event.stopPropagation(); showIndustryPreview('youtuber')">
            Preview
          </button>
          <button class="flex-1 bg-indigo-600 hover:bg-indigo-700 py-2 rounded-lg text-sm transition"
                  onclick="event.stopPropagation(); selectIndustry('youtuber')">
            Select
          </button>
        </div>
      </div>
      
      <!-- SME Owner -->
      <div class="industry-card bg-gray-700 rounded-xl p-6 hover:shadow-2xl transition-all cursor-pointer group"
           onclick="showIndustryPreview('sme_owner')">
        <div class="text-4xl mb-4 group-hover:scale-110 transition-transform">🏢</div>
        <h3 class="text-xl font-bold mb-2">SME Owner</h3>
        <p class="text-gray-400 text-sm mb-4">
          Automate your business operations
        </p>
        
        <ul class="text-sm text-gray-300 space-y-1 mb-4">
          <li>• Customer service bot</li>
          <li>• Invoice automation</li>
          <li>• Daily business digest</li>
        </ul>
        
        <div class="flex gap-2">
          <button class="flex-1 bg-gray-600 hover:bg-gray-500 py-2 rounded-lg text-sm transition"
                  onclick="event.stopPropagation(); showIndustryPreview('sme_owner')">
            Preview
          </button>
          <button class="flex-1 bg-indigo-600 hover:bg-indigo-700 py-2 rounded-lg text-sm transition"
                  onclick="event.stopPropagation(); selectIndustry('sme_owner')">
            Select
          </button>
        </div>
      </div>
      
      <!-- Continue for all 20 industries... -->
      
    </div>
    
    <!-- Pricing Note -->
    <div class="mt-12 text-center">
      <p class="text-gray-400">
        <span class="text-indigo-400 font-bold">RM50</span> for first industry • 
        <span class="text-indigo-400 font-bold">RM20</span> for each additional industry
      </p>
    </div>
    
  </div>
</section>

<!-- Industry Preview Modal -->
<div id="industry-modal" class="fixed inset-0 bg-black/80 hidden items-center justify-center z-50">
  <div class="bg-gray-800 rounded-2xl max-w-3xl w-full mx-4 max-h-[90vh] overflow-y-auto">
    
    <!-- Modal Header -->
    <div id="modal-header" class="p-6 border-b border-gray-700">
      <!-- Content injected by JS -->
    </div>
    
    <!-- Modal Body -->
    <div id="modal-body" class="p-6">
      <!-- Content injected by JS -->
    </div>
    
    <!-- Modal Footer -->
    <div class="p-6 border-t border-gray-700 flex gap-4">
      <button onclick="closeIndustryModal()" 
              class="px-6 py-3 border border-gray-600 rounded-lg hover:bg-gray-700 transition">
        Close
      </button>
      <button id="modal-select-btn"
              class="flex-1 bg-indigo-600 hover:bg-indigo-700 py-3 rounded-lg font-semibold transition"
              onclick="selectIndustryFromModal()">
        Select This Industry - RM50
      </button>
    </div>
    
  </div>
</div>
```

### JavaScript:

```javascript
// Industry Data
const industriesData = {
  youtuber: {
    icon: '🎬',
    name: 'YouTuber / Content Creator',
    tagline: 'Create viral content on autopilot',
    description: 'From topic to published video in one click. AI writes scripts, generates voiceovers, creates thumbnails, and auto-edits videos.',
    skills: [
      { name: 'Script-to-Voice', desc: 'AI writes scripts & generates professional voiceovers' },
      { name: 'CapCut Master', desc: 'Auto-edit videos with your signature style' },
      { name: 'Thumbnail Gen', desc: 'Create click-worthy thumbnails automatically' },
      { name: 'SEO Optimizer', desc: 'Auto-optimize titles, descriptions & tags' },
      { name: 'Comment Responder', desc: 'Engage with your community 24/7' }
    ],
    workflows: [
      { name: 'Daily Content Pipeline', desc: 'Topic → Script → Voice → Edit → Publish', timeSaved: '5 hours/video' },
      { name: 'Trending Topic Hunter', desc: 'Auto-discover viral topics in your niche', timeSaved: '2 hours/day' },
      { name: 'Comment Engagement', desc: 'Auto-reply and build community', timeSaved: '3 hours/day' }
    ],
    timeSavings: '10+ hours/week',
    customization: 'Script style, voice preference, editing style, thumbnail aesthetic',
    qaTime: '10-15 minutes'
  },
  
  sme_owner: {
    icon: '🏢',
    name: 'SME Business Owner',
    tagline: 'Automate your business operations',
    description: 'Handle customer service, invoicing, scheduling, and business intelligence automatically. Focus on growing your business.',
    skills: [
      { name: 'CS Bot Pro', desc: '24/7 customer support across WhatsApp, Telegram, Email' },
      { name: 'Invoice Automation', desc: 'Generate, send, and track invoices automatically' },
      { name: 'Daily Business Digest', desc: 'Morning briefing with news, market updates & alerts' },
      { name: 'Appointment Bot', desc: 'Handle bookings and reminders' },
      { name: 'Market Research', desc: 'Track competitors and industry trends' }
    ],
    workflows: [
      { name: 'Daily Business Digest', desc: 'Automated morning briefing', timeSaved: '1 hour/day' },
      { name: 'Customer Follow-up', desc: 'Post-purchase engagement & support', timeSaved: '3 hours/day' },
      { name: 'Weekly Invoice Run', desc: 'Auto-generate and send invoices', timeSaved: '4 hours/week' }
    ],
    timeSavings: '25+ hours/week',
    customization: 'Business type, brand voice, customer service style, escalation rules',
    qaTime: '15-20 minutes'
  },
  
  trader: {
    icon: '📈',
    name: 'Stock / Crypto Trader',
    tagline: 'Never miss a market move',
    description: 'Real-time market monitoring, news analysis, and portfolio tracking. Get alerts when markets move and opportunities arise.',
    skills: [
      { name: 'Market Monitor', desc: 'Track BTC, ETH, Gold, WTI with 3% alerts' },
      { name: 'News Analyzer', desc: 'Auto-fetch and summarize market news' },
      { name: 'Portfolio Tracker', desc: 'Monitor all your investments in one place' },
      { name: 'Risk Manager', desc: 'Get alerts on drawdowns and position sizing' },
      { name: 'Technical Analyzer', desc: 'Pattern recognition and signals' }
    ],
    workflows: [
      { name: 'Pre-Market Briefing', desc: 'Overnight changes + news + portfolio status', timeSaved: '1 hour/day' },
      { name: 'Risk Alert System', desc: 'Real-time portfolio risk monitoring', timeSaved: 'Constant vigilance' },
      { name: 'News Impact Scanner', desc: 'Auto-correlate news to price moves', timeSaved: '2 hours/day' }
    ],
    timeSavings: '3+ hours/day',
    customization: 'Assets to track, alert thresholds, risk tolerance, news sources',
    qaTime: '5-10 minutes'
  }
  
  // Continue for all 20 industries...
};

// Show Industry Preview Modal
function showIndustryPreview(industryId) {
  const data = industriesData[industryId];
  if (!data) return;
  
  // Build modal content
  const headerHtml = `
    <div class="flex items-center gap-4">
      <div class="text-5xl">${data.icon}</div>
      <div>
        <h2 class="text-2xl font-bold">${data.name}</h2>
        <p class="text-indigo-400">${data.tagline}</p>
      </div>
    </div>
  `;
  
  const bodyHtml = `
    <div class="space-y-6">
      
      <!-- Description -->
      <p class="text-gray-300">${data.description}</p>
      
      <!-- Skills -->
      <div>
        <h3 class="text-lg font-semibold mb-3">Included Skills</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
          ${data.skills.map(skill => `
            <div class="bg-gray-700 p-3 rounded-lg">
              <div class="font-medium text-indigo-400">${skill.name}</div>
              <div class="text-sm text-gray-400">${skill.desc}</div>
            </div>
          `).join('')}
        </div>
      </div>
      
      <!-- Workflows -->
      <div>
        <h3 class="text-lg font-semibold mb-3">Sample Workflows</h3>
        <div class="space-y-3">
          ${data.workflows.map(wf => `
            <div class="bg-gray-700 p-3 rounded-lg flex justify-between items-center">
              <div>
                <div class="font-medium">${wf.name}</div>
                <div class="text-sm text-gray-400">${wf.desc}</div>
              </div>
              <div class="text-green-400 text-sm whitespace-nowrap ml-4">Save ${wf.timeSaved}</div>
            </div>
          `).join('')}
        </div>
      </div>
      
      <!-- Stats -->
      <div class="bg-indigo-900/30 border border-indigo-500/30 rounded-lg p-4">
        <div class="grid grid-cols-3 gap-4 text-center">
          <div>
            <div class="text-2xl font-bold text-indigo-400">${data.timeSavings}</div>
            <div class="text-sm text-gray-400">Time Saved</div>
          </div>
          <div>
            <div class="text-2xl font-bold text-indigo-400">${data.skills.length}</div>
            <div class="text-sm text-gray-400">Skills Included</div>
          </div>
          <div>
            <div class="text-2xl font-bold text-indigo-400">${data.qaTime}</div>
            <div class="text-sm text-gray-400">Setup Time</div>
          </div>
        </div>
      </div>
      
      <!-- Customization -->
      <div class="text-sm text-gray-400">
        <strong>Personalized for you:</strong> ${data.customization}
      </div>
      
    </div>
  `;
  
  document.getElementById('modal-header').innerHTML = headerHtml;
  document.getElementById('modal-body').innerHTML = bodyHtml;
  document.getElementById('modal-select-btn').dataset.industry = industryId;
  
  document.getElementById('industry-modal').classList.remove('hidden');
  document.getElementById('industry-modal').classList.add('flex');
}

function closeIndustryModal() {
  document.getElementById('industry-modal').classList.add('hidden');
  document.getElementById('industry-modal').classList.remove('flex');
}

function selectIndustry(industryId) {
  // Redirect to payment/selection page
  window.location.href = `/select-industry?primary=${industryId}`;
}

function selectIndustryFromModal() {
  const industryId = document.getElementById('modal-select-btn').dataset.industry;
  selectIndustry(industryId);
}
```

### CSS:

```css
.industry-card {
  transition: all 0.3s ease;
}

.industry-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
}

/* Modal Animation */
#industry-modal {
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

#industry-modal > div {
  animation: slideUp 0.3s ease;
}

@keyframes slideUp {
  from { transform: translateY(20px); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}
```
