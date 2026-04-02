// Backend Server - TORO Cockpit
// Corre en localhost:3001
// Proporciona endpoints seguros para Claude API

import express from 'express'
import cors from 'cors'
import Anthropic from '@anthropic-ai/sdk'
import dotenv from 'dotenv'

dotenv.config({ path: './src/.env' })

const app = express()
const PORT = process.env.PORT || 3001

// Middleware
app.use(cors())
app.use(express.json())

// Initialize Anthropic client
const client = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
})

console.log('🚀 TORO Cockpit Backend Server')
console.log(`📍 API Key loaded: ${process.env.ANTHROPIC_API_KEY ? '✅' : '❌'}`)
console.log(`🔌 Starting on http://localhost:${PORT}\n`)

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() })
})

// POST /api/claude/generate-block
app.post('/api/claude/generate-block', async (req, res) => {
  try {
    const { vision } = req.body

    if (!vision) {
      return res.status(400).json({ error: 'vision field is required' })
    }

    console.log('📝 Generating block from vision...')
    console.log(`   Vision: ${vision.substring(0, 100)}...`)

    const message = await client.messages.create({
      model: 'claude-3-5-sonnet-20241022',
      max_tokens: 1024,
      messages: [
        {
          role: 'user',
          content: `You are a technical specification expert. Based on this vision/description, generate a structured block specification.

Vision: ${vision}

Respond ONLY with valid JSON in this format:
{
  "title": "Block Title",
  "description": "Detailed description",
  "requirements": ["req1", "req2"],
  "deliverables": ["del1", "del2"],
  "estimatedTime": "2-3 days",
  "priority": "high"
}`,
        },
      ],
    })

    const content = message.content[0]
    if (content.type === 'text') {
      try {
        const parsed = JSON.parse(content.text)
        console.log(`✅ Block generated: ${parsed.title}`)
        return res.json({ success: true, data: parsed })
      } catch (parseErr) {
        console.log('⚠️  Could not parse response as JSON, returning as text')
        return res.json({
          success: true,
          data: {
            title: 'Generated Block',
            description: content.text,
            requirements: [],
            deliverables: [],
            estimatedTime: 'TBD',
            priority: 'medium',
          },
        })
      }
    }

    res.status(500).json({ error: 'Invalid response format from Claude' })
  } catch (error) {
    console.error('❌ API Error:', error.message)
    res.status(500).json({
      success: false,
      error: error.message || 'Error generating block',
    })
  }
})

// POST /api/claude/improve-prd
app.post('/api/claude/improve-prd', async (req, res) => {
  try {
    const { prd, feedback } = req.body

    if (!prd || !feedback) {
      return res
        .status(400)
        .json({ error: 'prd and feedback fields are required' })
    }

    console.log('📝 Improving PRD...')
    console.log(`   Feedback: ${feedback.substring(0, 100)}...`)

    const message = await client.messages.create({
      model: 'claude-3-5-sonnet-20241022',
      max_tokens: 2048,
      messages: [
        {
          role: 'user',
          content: `You are a product manager. Improve this PRD based on the feedback provided.

Current PRD:
${prd}

Feedback to incorporate:
${feedback}

Respond with the improved PRD. Keep the same format and structure.`,
        },
      ],
    })

    const content = message.content[0]
    if (content.type === 'text') {
      console.log('✅ PRD improved successfully')
      return res.json({ success: true, data: content.text })
    }

    res.status(500).json({ error: 'Invalid response format from Claude' })
  } catch (error) {
    console.error('❌ API Error:', error.message)
    res.status(500).json({
      success: false,
      error: error.message || 'Error improving PRD',
    })
  }
})

// Error handling
app.use((err, req, res, next) => {
  console.error('🔴 Server error:', err)
  res.status(500).json({ error: 'Internal server error' })
})

// Start server
app.listen(PORT, () => {
  console.log(`✅ Server running on http://localhost:${PORT}`)
  console.log(`   Health check: http://localhost:${PORT}/health`)
  console.log(`   Generate Block: POST http://localhost:${PORT}/api/claude/generate-block`)
  console.log(`   Improve PRD: POST http://localhost:${PORT}/api/claude/improve-prd\n`)
})
