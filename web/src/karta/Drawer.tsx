/** Висувні панелі й вікна: браузер сам тримає в них фокус і закриває клавішею Escape. */
import { type ReactNode, useEffect, useRef } from 'react';

interface Props { title: string; close: string; onClose: () => void; children: ReactNode }
function Modal({ className, title, close, onClose, children }: Props & { className: string }) {
  const dialog = useRef<HTMLDialogElement>(null);
  useEffect(() => { dialog.current?.showModal(); }, []);
  return (
    <dialog ref={dialog} className={className} aria-label={title} onClose={onClose} onClick={({ target }) => { if (target === dialog.current) dialog.current?.close(); }}>
      <div className="nc-modal-in">
        <div className="nc-modal-head"><h2>{title}</h2><button type="button" className="nc-pop-x" aria-label={close} title={close} onClick={() => dialog.current?.close()}>×</button></div>
        {children}
      </div>
    </dialog>
  );
}
export const Drawer = ({ side, ...props }: Props & { side: 'left' | 'right' }) => <Modal className={`nc-drawer nc-drawer-${side}`} {...props} />;
export const Window = (props: Props) => <Modal className="nc-window" {...props} />;
