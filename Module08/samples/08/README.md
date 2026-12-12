# Windows 11 Chat Sample - Foundry Local

A modern chat application for Windows 11 that integrates Microsoft Foundry Local with a beautiful native interface. Built with Electron and following Microsoft's official Foundry Local patterns.

## Overview

This sample demonstrates how to create a production-ready chat application that leverages local AI models through Foundry Local, providing users with privacy-focused AI conversations without cloud dependencies.

## Features

### 🎨 **Windows 11 Native Design**
- Fluent Design System integration
- Mica material effects and transparency
- Native Windows 11 theming support
- Responsive layout for all screen sizes
- Dark/Light mode automatic switching

### 🤖 **AI Model Integration**
- Foundry Local service integration
- Multiple model support with hot-swapping
- Real-time streaming responses
- Local and cloud model switching
- Model health monitoring and status

### 💬 **Chat Experience**
- Real-time typing indicators
- Message history persistence
- Export chat conversations
- Custom system prompts
- Conversation branching and management

### ⚡ **Performance Features**
- Lazy loading and virtualization
- Optimized rendering for long conversations
- Background model preloading
- Efficient memory management
- Smooth animations and transitions

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Windows 11 Chat App                     │
├─────────────────┬─────────────────┬─────────────────────────┤
│   Electron UI   │   IPC Bridge    │    Foundry Manager      │
│                 │                 │                         │
│ • Fluent Design │ • Secure Comms  │ • Model Loading         │
│ • Chat Interface│ • Event Routing │ • Health Monitoring     │
│ • Settings      │ • State Sync    │ • Performance Tracking │
│ • Themes        │ • Error Handler │ • Resource Management   │
└─────────────────┴─────────────────┴─────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│               Microsoft Foundry Local Service               │
│                                                             │
│ • Local Model Hosting    • OpenAI API Compatibility        │
│ • Real-time Inference    • Model Catalog Management        │
│ • Streaming Responses    • Health & Status Monitoring      │
└─────────────────────────────────────────────────────────────┘
```

## Prerequisites

### System Requirements
- **OS**: Windows 11 (22H2 or later recommended)
- **RAM**: 8GB minimum, 16GB+ recommended for larger models
- **Storage**: 10GB+ free space for models
- **GPU**: Optional but recommended for faster inference

### Software Dependencies
- **Node.js**: v20.0.0 or later (required by the Foundry Local JavaScript SDK 2.0.0)
- **Foundry Local**: Latest version from Microsoft
- **Foundry Local JavaScript SDK**: 2.0.0 (installed with `npm install`)
- **Git**: For cloning and development

The JavaScript SDK package version is separate from the Foundry Local runtime version. This sample uses JavaScript SDK 2.0.0 with a Foundry Local 2.5.0 runtime.

## Installation

### 1. Install Foundry Local
```powershell
# Download from GitHub releases and install
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
```

### 2. Clone and Setup
```bash
# Navigate to sample directory
cd Module08/samples/08

# Install dependencies
npm install

# Install Electron if not global
npm install -g electron
```

### 3. Configure Environment
```powershell
# Optional: Set cloud model credentials for hybrid mode
$env:AZURE_OPENAI_KEY="your-api-key"
$env:AZURE_OPENAI_ENDPOINT="your-endpoint"
$env:AZURE_OPENAI_MODEL="your-deployment-name"
```

For cloud deployments, use an exact GA Foundry model/version/offer/region only when official lifecycle evidence shows it won't be deprecated before 2027-08-12. A retirement date after the cutoff doesn't prove the model remains non-deprecated through that date. Keep the deployment name as a placeholder if the lifecycle sources don't establish the required runway.

### 4. Run the Application
```bash
# Development mode
npm start

# Production build
npm run build
npm run dist
```

## Project Structure

```
08/
├── README.md                 # This documentation
├── package.json             # Project dependencies and scripts
├── electron.js              # Main Electron process
├── preload.js              # Secure preload script
├── src/
│   ├── index.html          # Main application UI
│   ├── styles/
│   │   ├── fluent.css      # Windows 11 Fluent Design
│   │   ├── chat.css        # Chat interface styles
│   │   └── themes.css      # Light/Dark theme support
│   ├── scripts/
│   │   ├── app.js          # Main application logic
│   │   ├── chat.js         # Chat functionality
│   │   ├── models.js       # Model management
│   │   ├── settings.js     # Settings and preferences
│   │   └── utils.js        # Utility functions
│   └── assets/
│       ├── icons/          # Application icons
│       ├── sounds/         # Notification sounds
│       └── images/         # UI images and illustrations
├── foundry/
│   ├── manager.js          # Foundry Local integration
│   └── health.js           # Health monitoring
└── build/
    ├── icon.ico            # Windows application icon
    └── installer.nsi       # NSIS installer script
```

## Key Features Deep Dive

### Windows 11 Integration

**Fluent Design System**
- Mica background materials
- Acrylic transparency effects
- Rounded corners and modern spacing
- Native Windows 11 color palette
- Semantic color tokens for accessibility

**Native Windows Features**
- Jump list integration for recent chats
- Windows notifications for new messages
- Taskbar progress for model operations
- System tray integration with quick actions
- Windows Hello authentication support

### AI Model Management

**Local Models**
```javascript
import { FoundryLocalManager } from 'foundry-local-sdk';
import OpenAI from 'openai';

const manager = await FoundryLocalManager.createAsync({
    appName: 'EdgeAIForBeginners'
});
const model = await manager.catalog.getModel('qwen3-0.6b');
if (!model.isCached) {
    await model.download();
}
await model.load();
await manager.startWebService();

const client = new OpenAI({
    baseURL: `${manager.urls[0]}/v1`,
    apiKey: 'none'
});
const response = await client.chat.completions.create({
    model: model.id,
    messages: [{ role: 'user', content: 'Hello from Foundry Local.' }]
});
console.log(response.choices[0].message.content);

await model.unload();
manager.dispose();
```

**Hybrid Cloud/Local Support**
```javascript
// Seamless switching between local and cloud models
if (useCloudModel) {
    await chatManager.switchToCloud('your-deployment-name');
} else {
    await chatManager.switchToLocal('qwen3-0.6b');
}
```

### Chat Interface Features

**Real-time Streaming**
- Token-by-token response display
- Smooth typing animations
- Cancellable requests
- Typing indicators and status

**Conversation Management**
- Persistent chat history
- Conversation export/import
- Message search and filtering
- Conversation branching
- Custom system prompts per conversation

**Accessibility**
- Full keyboard navigation
- Screen reader compatibility
- High contrast mode support
- Customizable font sizes
- Voice input integration

## Usage Examples

### Basic Chat Integration
```javascript
const response = await client.chat.completions.create({
    model: model.id,
    messages: [
        { role: 'system', content: 'You are a helpful physics teacher.' },
        { role: 'user', content: 'Explain quantum computing.' }
    ]
});
console.log(response.choices[0].message.content);

// Handle streaming responses
const stream = await client.chat.completions.create({
    model: model.id,
    messages: [{ role: 'user', content: 'Explain quantum computing.' }],
    stream: true
});
for await (const chunk of stream) {
    process.stdout.write(chunk.choices[0]?.delta?.content || '');
}
```

### Model Management
```javascript
const modelManager = await FoundryLocalManager.createAsync({
    appName: 'EdgeAIForBeginners'
});
const nextModel = await modelManager.catalog.getModel('qwen2.5-0.5b');
if (!nextModel.isCached) {
    await nextModel.download(progress => console.log(`${progress}% downloaded`));
}
await nextModel.load();
console.log(`Loaded ${nextModel.alias} (${nextModel.id})`);
await nextModel.unload();
modelManager.dispose();
```

### Settings and Customization
```javascript
// Configure chat behavior
const settings = {
    theme: 'system', // auto, light, dark
    model: 'qwen3-0.6b',
    streaming: true,
    maxTokens: 1000,
    temperature: 0.7,
    systemPrompt: 'You are a helpful assistant.'
};

await settingsManager.updateSettings(settings);
```

## Configuration Options

### Application Settings
- **Theme**: Auto, Light, Dark mode
- **Model**: Default model selection
- **Performance**: Inference settings
- **Privacy**: Data retention policies
- **Notifications**: Message alerts
- **Shortcuts**: Keyboard shortcuts

### Chat Settings
- **Streaming**: Enable/disable real-time responses
- **Context Length**: Conversation memory
- **Temperature**: Response creativity
- **Max Tokens**: Response length limits
- **System Prompts**: Default assistant behavior

### Model Settings
- **Auto-download**: Automatic model updates
- **Cache Size**: Local model storage limits
- **Performance Mode**: CPU vs GPU preferences
- **Health Checks**: Monitoring intervals

## Development

### Building from Source
```bash
# Install development dependencies
npm install

# Run in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Debugging
```bash
# Enable debug mode
set DEBUG=foundry-chat:*
npm start

# View developer tools
# Press F12 in the application
```

### Testing
```bash
# Run unit tests
npm test

# Run integration tests
npm run test:integration

# Run end-to-end tests
npm run test:e2e
```

## Performance Optimization

### Memory Management
- Efficient message virtualization
- Automatic garbage collection
- Model memory monitoring
- Resource cleanup on exit

### Rendering Optimization
- Virtual scrolling for long conversations
- Lazy loading of message history
- Optimized React/DOM updates
- GPU-accelerated animations

### Network Optimization
- Connection pooling
- Request batching
- Automatic retry logic
- Offline mode support

## Security Considerations

### Data Privacy
- Local-first architecture
- No cloud data transmission (local mode)
- Encrypted conversation storage
- Secure credential management

### Application Security
- Sandboxed renderer processes
- Content Security Policy (CSP)
- No remote code execution
- Secure IPC communication

## Troubleshooting

### Common Issues

**Foundry Local Not Starting**
```powershell
# Check service status
foundry server status

# Start a model and its service
foundry run qwen3-0.6b
```

**Model Loading Failures**
- Verify sufficient disk space
- Check internet connection for downloads
- Ensure GPU drivers are updated
- Try different model variants

**Performance Issues**
- Monitor system resources
- Adjust model settings
- Enable hardware acceleration
- Close other resource-intensive applications

### Debug Mode
Enable debug logging by setting environment variables:
```powershell
$env:DEBUG="foundry:*"
$env:FOUNDRY_LOG_LEVEL="debug"
```

## Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Install dependencies: `npm install`
4. Make changes and test
5. Submit a pull request

### Code Style
- ESLint configuration provided
- Prettier for code formatting
- TypeScript for type safety
- JSDoc comments for documentation

## Learning Outcomes

After completing this sample, you will understand:

1. **Windows 11 Native Development**
   - Fluent Design System implementation
   - Native Windows integration
   - Electron security best practices

2. **AI Model Integration**
   - Foundry Local service architecture
   - Model lifecycle management
   - Performance monitoring and optimization

3. **Real-time Chat Systems**
   - Streaming response handling
   - Conversation state management
   - User experience patterns

4. **Production Application Development**
   - Error handling and recovery
   - Performance optimization
   - Security considerations
   - Testing strategies

## Next Steps

- **Sample 09**: Multi-Agent Orchestration System
- **Sample 10**: Foundry Local as Tools Integration
- **Advanced Topics**: Custom model fine-tuning
- **Deployment**: Enterprise deployment patterns

## License

This sample follows the same license as the Microsoft Foundry Local project.