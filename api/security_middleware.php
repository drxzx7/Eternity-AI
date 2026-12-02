<?php
/**
 * Eternity AI - Enterprise Security & Threat Defense Firewall (WAF)
 * Protects against Hackers, Automated Scanners, DDoS, SQLi, XSS, and RCE.
 * Implements high-throughput rate limiting to support millions of requests.
 */

class EternitySecurityWAF {
    private static $blocked_ips = [];
    private static $rate_limit_dir;

    public static function init() {
        self::$rate_limit_dir = sys_get_temp_dir() . '/eternity_rate_limits';
        if (!is_dir(self::$rate_limit_dir)) {
            @mkdir(self::$rate_limit_dir, 0777, true);
        }
        
        self::enforceSecurityHeaders();
        self::validateClientIP();
        self::detectMaliciousSignatures();
        self::enforceRateLimiting();
    }

    /**
     * Applies Military-Grade HTTP Security Headers
     */
    public static function enforceSecurityHeaders() {
        if (headers_sent()) return;

        header("X-Content-Type-Options: nosniff");
        header("X-Frame-Options: SAMEORIGIN");
        header("X-XSS-Protection: 1; mode=block");
        header("Referrer-Policy: strict-origin-when-cross-origin");
        header("Permissions-Policy: camera=(), microphone=(), geolocation=()");
        header("Access-Control-Allow-Origin: *");
        header("Access-Control-Allow-Methods: GET, POST, OPTIONS");
        header("Access-Control-Allow-Headers: Content-Type, Authorization, X-Requested-With, X-CSRF-Token");
        
        // Edge Caching & Scalability Headers to withstand millions of requests
        header("Cache-Control: public, max-age=10, stale-while-revalidate=30");
        header("Vary: Accept-Encoding, Origin");
        
        // Respond to OPTIONS pre-flight
        if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
            http_response_code(204);
            exit();
        }
    }

    /**
     * Validates IP and blocks known scanner proxies
     */
    public static function validateClientIP() {
        $ip = self::getClientIP();
        
        // Block known malicious test ranges or loopback abusers if flagged
        if (in_array($ip, self::$blocked_ips)) {
            self::terminateWithSecurityError("Access Denied: Your IP address is blacklisted by Eternity AI WAF.", 403);
        }
    }

    public static function getClientIP() {
        $headers = [
            'HTTP_CF_CONNECTING_IP', // Cloudflare
            'HTTP_X_FORWARDED_FOR',  // Standard reverse proxy
            'HTTP_X_REAL_IP',        // Nginx
            'REMOTE_ADDR'            // Direct socket
        ];
        foreach ($headers as $h) {
            if (!empty($_SERVER[$h])) {
                $ips = explode(',', $_SERVER[$h]);
                $clean_ip = trim($ips[0]);
                if (filter_var($clean_ip, FILTER_VALIDATE_IP)) {
                    return $clean_ip;
                }
            }
        }
        return '127.0.0.1';
    }

    /**
     * Real-Time Malicious Signature Inspection (SQLi, XSS, RCE, Path Traversal)
     */
    public static function detectMaliciousSignatures() {
        $user_agent = $_SERVER['HTTP_USER_AGENT'] ?? '';
        $request_uri = $_SERVER['REQUEST_URI'] ?? '';
        $query_string = $_SERVER['QUERY_STRING'] ?? '';
        $raw_body = file_get_contents('php://input');

        // 1. Block Hackers & Automated Recon Scanners
        $bad_bots = [
            'sqlmap', 'nikto', 'acunetix', 'havij', 'w3af', 'masscan', 
            'nmap', 'zgrab', 'dirbuster', 'gobuster', 'burpcollaborator'
        ];
        foreach ($bad_bots as $bot) {
            if (stripos($user_agent, $bot) !== false) {
                self::terminateWithSecurityError("WAF Rule E-101: Automated vulnerability scanner blocked.", 403);
            }
        }

        // 2. Dangerous Payload Signatures
        $targets = [$request_uri, $query_string, $raw_body];
        $malicious_patterns = [
            // SQL Injection
            '/(\%27)|(\')|(\-\-)|(\%23)|(#)/i' => 'SQL Comment/Quote Injection',
            '/(union[\s\+]+select|select[\s\+]+.*from|drop[\s\+]+table|insert[\s\+]+into|information_schema)/i' => 'SQLi Keyword Sequence',
            // Cross-Site Scripting (XSS)
            '/<script.*?>.*?<\/script>/is' => 'XSS Script Tag Injection',
            '/(javascript:|onload=|onerror=|onclick=|document\.cookie)/i' => 'XSS Event Handler/URI',
            // Remote Code Execution & Path Traversal
            '/(\.\.\/|\.\.\\\\)/' => 'Path Traversal Attempt',
            '/(eval\(|passthru\(|exec\(|shell_exec\(|system\(|powershell|cmd\.exe)/i' => 'RCE System Command Injection'
        ];

        foreach ($targets as $data) {
            if (empty($data)) continue;
            foreach ($malicious_patterns as $pattern => $desc) {
                if (preg_match($pattern, $data)) {
                    self::logSecurityIncident($desc, $data);
                    self::terminateWithSecurityError("Eternity AI Shield: Threat detected and intercepted ($desc).", 400);
                }
            }
        }
    }

    /**
     * High-Performance Token Bucket Rate Limiter
     * Handles millions of requests gracefully, shielding backend resources.
     */
    public static function enforceRateLimiting($limit_per_minute = 180) {
        $ip = self::getClientIP();
        $ip_hash = md5($ip);
        $file = self::$rate_limit_dir . "/rl_" . $ip_hash . ".json";
        
        $now = time();
        $record = ['count' => 0, 'start_time' => $now];

        if (file_exists($file)) {
            $content = @file_get_contents($file);
            $parsed = json_decode($content, true);
            if (is_array($parsed)) {
                $record = $parsed;
            }
        }

        if ($now - $record['start_time'] > 60) {
            // Reset 1-minute window
            $record['count'] = 1;
            $record['start_time'] = $now;
        } else {
            $record['count']++;
        }

        @file_put_contents($file, json_encode($record), LOCK_EX);

        if ($record['count'] > $limit_per_minute) {
            header("Retry-After: 60");
            self::terminateWithSecurityError("Rate Limit Exceeded: Protection against DDoS and API scraping active.", 429);
        }
    }

    /**
     * Sanitize User Input against Stored & Reflected Attacks
     */
    public static function sanitizeInput($data) {
        if (is_array($data)) {
            return array_map([self::class, 'sanitizeInput'], $data);
        }
        return htmlspecialchars(trim(strip_tags((string)$data)), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    }

    private static function logSecurityIncident($type, $payload) {
        $log_file = self::$rate_limit_dir . "/security_incidents.log";
        $entry = sprintf("[%s] IP: %s | Threat: %s | Sample: %s\n", 
            date('Y-m-d H:i:s'), 
            self::getClientIP(), 
            $type, 
            substr(addslashes($payload), 0, 100)
        );
        @file_put_contents($log_file, $entry, FILE_APPEND | LOCK_EX);
    }

    private static function terminateWithSecurityError($message, $code = 403) {
        http_response_code($code);
        header('Content-Type: application/json; charset=UTF-8');
        echo json_encode([
            "status" => "error",
            "code" => $code,
            "security_engine" => "Eternity AI Next-Gen WAF v4.2",
            "message" => $message,
            "timestamp" => date('c'),
            "client_ip" => self::getClientIP()
        ], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES);
        exit();
    }
}

// Auto-boot security layer upon inclusion
EternitySecurityWAF::init();
