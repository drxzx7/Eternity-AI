const { spawn } = require('child_process');
const path = require('path');

const server = spawn('node', [path.join(__dirname, 'server.js')], { stdio: 'pipe' });

server.stdout.on('data', data => {
    process.stdout.write('[SERVER] ' + data);
});

server.stderr.on('data', data => {
    process.stderr.write('[SERVER-ERR] ' + data);
});

setTimeout(() => {
    const test = spawn('node', [path.join(__dirname, 'test_suite.js')], { stdio: 'inherit' });
    test.on('close', code => {
        server.kill();
        process.exit(code);
    });
}, 1200);
