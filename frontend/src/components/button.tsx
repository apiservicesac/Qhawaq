import type * as React from 'react'
import { cn } from '@/lib/utils'
import { buttonVariants, type ButtonVariants } from './button_variants'
import Spinner from './spinner'

interface ButtonProps extends React.ComponentProps<'button'>, ButtonVariants {
  loading?: boolean
  icon?:    React.ElementType
}

export default function Button({ children, loading, disabled, variant, size, icon: Icon, className, ...props }: ButtonProps) {
  return (
    <button type="button" {...props} disabled={loading || disabled} className={cn(buttonVariants({ variant, size }), className)}>
      {loading ? <Spinner /> : Icon && <Icon aria-hidden />}
      {children}
    </button>
  )
}
