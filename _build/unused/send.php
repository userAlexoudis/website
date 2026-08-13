<?php
/**
 * Παραλαβή αιτημάτων ραντεβού — Καρδιολογικό Ιατρείο Αλεξούδη Αποστόλου
 * Built by CLINICBRAIN · https://clinicbrain.gr/
 *
 * ΡΥΘΜΙΣΗ (μία φορά, μετά το ανέβασμα στη φιλοξενία):
 *   1. Στο $TO βάλτε το email που θα λαμβάνει τα αιτήματα.
 *   2. Στο $FROM βάλτε μια διεύθυνση ΤΟΥ ΙΔΙΟΥ domain με τον ιστότοπο
 *      (π.χ. noreply@kardiologos-orestiada.gr). Αν στείλετε "από" hotmail,
 *      τα μηνύματα θα καταλήγουν σε ανεπιθύμητα.
 *   3. Βεβαιωθείτε ότι το domain έχει εγγραφή SPF στο DNS.
 */

declare(strict_types=1);

$TO       = 'apocardio@hotmail.com';
$FROM     = 'noreply@kardiologos-orestiada.gr';
$SITE     = 'Καρδιολογικό Ιατρείο Αλεξούδη Αποστόλου';
$LOG_FILE = __DIR__ . '/.aitimata.log';   // τοπικό αντίγραφο ασφαλείας

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

function out(bool $ok, string $error = ''): void {
    echo json_encode(['ok' => $ok, 'error' => $error], JSON_UNESCAPED_UNICODE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    http_response_code(405);
    out(false, 'Μη έγκυρο αίτημα.');
}

/* ---------- παγίδα spam ---------- */
if (!empty($_POST['website'])) {
    out(true);              // bot: απαντάμε θετικά χωρίς να στείλουμε τίποτα
}

/* ---------- απλό όριο συχνότητας ανά IP ---------- */
$ip    = $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0';
$stamp = sys_get_temp_dir() . '/cb_' . md5($ip);
if (is_file($stamp) && (time() - (int) filemtime($stamp)) < 30) {
    http_response_code(429);
    out(false, 'Μόλις στείλατε ένα αίτημα. Δοκιμάστε ξανά σε λίγο ή καλέστε στο 25520 22998.');
}
@touch($stamp);

/* ---------- καθαρισμός εισόδου ---------- */
$clean = static function (string $key, int $max = 500): string {
    $v = (string) ($_POST[$key] ?? '');
    $v = str_replace(["\r", "\0"], '', $v);
    $v = trim($v);
    if (function_exists('mb_substr')) {
        return mb_substr($v, 0, $max, 'UTF-8');
    }
    return substr($v, 0, $max);
};

$name    = $clean('name', 120);
$phone   = $clean('phone', 40);
$email   = $clean('email', 160);
$reason  = $clean('reason', 120);
$slot    = $clean('slot', 120);
$message = $clean('message', 3000);
$consent = isset($_POST['consent']);

/* ---------- έλεγχοι ---------- */
$errors = [];
if (mb_strlen($name, 'UTF-8') < 3)                       $errors[] = 'ονοματεπώνυμο';
if (!preg_match('/^(?:\+?30)?(2\d{9}|6\d{9})$/', preg_replace('/[\s.()-]/', '', $phone))) {
    $errors[] = 'τηλέφωνο';
}
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) $errors[] = 'email';
if (!$consent)                                            $errors[] = 'συγκατάθεση';

if ($errors) {
    http_response_code(422);
    out(false, 'Ελέγξτε: ' . implode(', ', $errors) . '.');
}

/* ---------- σύνθεση μηνύματος ---------- */
$lines = [
    'Νέο αίτημα ραντεβού από τον ιστότοπο',
    str_repeat('=', 38),
    '',
    'Ονοματεπώνυμο : ' . $name,
    'Τηλέφωνο      : ' . $phone,
    'Email         : ' . ($email !== '' ? $email : '—'),
    'Λόγος         : ' . ($reason !== '' ? $reason : '—'),
    'Προτίμηση ώρας: ' . ($slot !== '' ? $slot : '—'),
    '',
    'Μήνυμα:',
    ($message !== '' ? $message : '—'),
    '',
    str_repeat('-', 38),
    'Ημερομηνία : ' . date('d/m/Y H:i'),
    'IP         : ' . $ip,
];
$body = implode("\n", $lines);

$subject = 'Αίτημα ραντεβού – ' . $name;
$encodedSubject = '=?UTF-8?B?' . base64_encode($subject) . '?=';
$fromName = '=?UTF-8?B?' . base64_encode($SITE) . '?=';

$headers = [
    'From: ' . $fromName . ' <' . $FROM . '>',
    'Reply-To: ' . ($email !== '' ? $email : $FROM),
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'MIME-Version: 1.0',
    'X-Mailer: CLINICBRAIN',
];

/* τοπικό αντίγραφο, ώστε να μη χαθεί αίτημα αν αποτύχει το mail() */
@file_put_contents($LOG_FILE, $body . "\n\n" . str_repeat('#', 50) . "\n\n", FILE_APPEND | LOCK_EX);

$sent = @mail($TO, $encodedSubject, $body, implode("\r\n", $headers), '-f' . $FROM);

if (!$sent) {
    http_response_code(500);
    out(false, 'Η αποστολή δεν ολοκληρώθηκε. Καλέστε μας στο 25520 22998.');
}

out(true);
