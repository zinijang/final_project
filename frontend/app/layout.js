export const metadata = { title: '셀러 통합 관리' };

const menu = [
  ['/', '대시보드'], ['/products', '상품 등록'], ['/orders', '주문·재고'], ['/sales', '매출·정산'], ['/cs', 'CS·리뷰'],
];

export default function RootLayout({ children }) {
  return (
    <html lang="ko">
      <body style={{ margin: 0, fontFamily: 'system-ui, sans-serif' }}>
        <nav style={{ display: 'flex', gap: 16, padding: '12px 20px', borderBottom: '1px solid #ddd' }}>
          {menu.map(([href, label]) => <a key={href} href={href}>{label}</a>)}
        </nav>
        <main style={{ padding: 20 }}>{children}</main>
      </body>
    </html>
  );
}
